"""Firebase API client for Heatfan."""
import time
import aiohttp
from .const import AUTH_URL, REFRESH_URL, DB_URL

# Firebase foutcodes die duiden op ongeldige inloggegevens / geblokkeerd account
AUTH_ERROR_CODES = {
    "EMAIL_NOT_FOUND",
    "INVALID_PASSWORD",
    "INVALID_LOGIN_CREDENTIALS",
    "USER_DISABLED",
}


class HeatfanApiError(Exception):
    """Exception raised for Heatfan API errors."""


class HeatfanAuthError(HeatfanApiError):
    """Exception raised for Heatfan authentication errors."""


class HeatfanApi:
    """Client to communicate with Heatfan Firebase backend."""

    def __init__(self, session: aiohttp.ClientSession, email: str, password: str) -> None:
        self._session = session
        self._email = email
        self._password = password
        self._id_token: str | None = None
        self._refresh_token: str | None = None
        self._uid: str | None = None
        self._expires_at: float = 0

    async def authenticate(self) -> None:
        """Sign in with email and password."""
        payload = {
            "email": self._email,
            "password": self._password,
            "returnSecureToken": True,
        }
        async with self._session.post(AUTH_URL, json=payload) as resp:
            data = await resp.json()
            if resp.status != 200 or "idToken" not in data:
                error_msg = data.get("error", {}).get("message", "Onbekend")
                # Controleer of Firebase de inloggegevens weigert
                if any(code in error_msg for code in AUTH_ERROR_CODES):
                    raise HeatfanAuthError(f"Authenticatie geweigerd: {error_msg}")
                raise HeatfanApiError(f"Inloggen mislukt: {error_msg}")
            self._id_token = data["idToken"]
            self._refresh_token = data["refreshToken"]
            self._uid = data["localId"]
            self._expires_at = time.time() + int(data.get("expiresIn", 3600)) - 120

    async def _ensure_token(self) -> str:
        """Ensure we have a valid Firebase ID token."""
        if not self._id_token or not self._uid:
            await self.authenticate()
        elif time.time() >= self._expires_at and self._refresh_token:
            payload = {"grant_type": "refresh_token", "refresh_token": self._refresh_token}
            async with self._session.post(REFRESH_URL, data=payload) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    self._id_token = data["id_token"]
                    self._refresh_token = data["refresh_token"]
                    self._expires_at = time.time() + int(data.get("expires_in", 3600)) - 120
                else:
                    await self.authenticate()
        return self._id_token  # type: ignore[return-value]

    async def get_live_data(self) -> dict:
        """Fetch all rooms and devices from Realtime Database."""
        token = await self._ensure_token()
        url = f"{DB_URL}/heatfan-controller-dc/live-data/{self._uid}/room.json?auth={token}"
        async with self._session.get(url) as resp:
            if resp.status == 401:
                raise HeatfanAuthError("Token ongeldig of verlopen (HTTP 401)")
            if resp.status != 200:
                raise HeatfanApiError(f"Fout bij ophalen data: HTTP {resp.status}")
            data = await resp.json()
            return data or {}

    async def set_mode(self, room: str, device_id: str, mode: int) -> None:
        """Set operating mode (0-6) for a controller."""
        token = await self._ensure_token()
        url = f"{DB_URL}/heatfan-controller-dc/live-data/{self._uid}/room/{room}/{device_id}/user/mode.json?auth={token}"
        async with self._session.put(url, json=mode) as resp:
            if resp.status == 401:
                raise HeatfanAuthError("Token ongeldig of verlopen (HTTP 401)")
            if resp.status != 200:
                raise HeatfanApiError(f"Fout bij instellen modus: HTTP {resp.status}")


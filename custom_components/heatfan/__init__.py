"""The Heatfan WiFi Controller integration."""
from datetime import timedelta
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import HeatfanApi, HeatfanApiError, HeatfanAuthError
from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.SENSOR, Platform.SELECT]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Heatfan from a config entry."""
    session = async_get_clientsession(hass)
    api = HeatfanApi(session, entry.data[CONF_EMAIL], entry.data[CONF_PASSWORD])

    async def _async_update_data():
        try:
            raw_rooms = await api.get_live_data()
            devices = {}
            for room_name, room_devices in raw_rooms.items():
                if not isinstance(room_devices, dict):
                    continue
                for dev_id, dev_data in room_devices.items():
                    if isinstance(dev_data, dict):
                        devices[dev_id] = {
                            "room": room_name,
                            "device_id": dev_id,
                            "name": dev_data.get("deviceName", dev_id),
                            "firmware": dev_data.get("firmware-version"),
                            "status": dev_data.get("status", {}),
                            "user": dev_data.get("user", {}),
                        }
            return devices
        except HeatfanAuthError as err:
            raise ConfigEntryAuthFailed(f"Invalid credentials for Heatfan: {err}") from err
        except HeatfanApiError as err:
            raise UpdateFailed(f"Error communicating with Heatfan API: {err}") from err

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name=DOMAIN,
        update_method=_async_update_data,
        update_interval=timedelta(seconds=30),
    )

    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {
        "api": api,
        "coordinator": coordinator,
    }

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok

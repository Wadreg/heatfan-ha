"""Constants for the Heatfan integration."""

DOMAIN = "heatfan"
API_KEY = "AIzaSyAviJOJdriDmOKJQtumhky632Cj8-9tyuc"
AUTH_URL = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"
REFRESH_URL = f"https://securetoken.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"
DB_URL = "https://heatfan-database-default-rtdb.europe-west1.firebasedatabase.app"

MODE_OPTIONS = {
    0: "Uit (0)",
    1: "Modus 1",
    2: "Modus 2",
    3: "Modus 3",
    4: "Modus 4",
    5: "Modus 5",
    6: "Modus 6 (Boost)",
}

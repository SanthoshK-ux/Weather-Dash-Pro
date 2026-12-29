import os
from dotenv import load_dotenv

load_dotenv()

API_KEY      = os.getenv("OPENWEATHER_API_KEY", "")
BASE_URL     = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

if not API_KEY:
    raise RuntimeError("OPENWEATHER_API_KEY environment variable is not set")

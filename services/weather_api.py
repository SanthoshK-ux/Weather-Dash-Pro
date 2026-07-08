import requests
from config import API_KEY, BASE_URL, FORECAST_URL


def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    return None


def get_weather_by_coords(lat, lon):
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    return None


def get_forecast(city):
    params = {"q": city, "appid": API_KEY, "units": "metric", "cnt": 40}
    response = requests.get(FORECAST_URL, params=params)
    if response.status_code == 200:
        return response.json()
    return None


def get_forecast_by_coords(lat, lon):
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric", "cnt": 40}
    response = requests.get(FORECAST_URL, params=params)
    if response.status_code == 200:
        return response.json()
    return None

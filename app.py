from flask import Flask, render_template, request, session, jsonify
from services.weather_api import get_weather, get_forecast, get_weather_by_coords, get_forecast_by_coords
from utils.helper import format_weather, format_forecast, format_hourly
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(24)


@app.route("/")
def home():
    history = session.get("history", [])
    return render_template("index.html", history=history)


@app.route("/map")
def map_view():
    return render_template("map.html")


@app.route("/weather", methods=["POST"])
def weather():
    city = request.form.get("city", "").strip()
    if not city:
        return render_template("error.html", msg="Please enter a city name.")

    data     = get_weather(city)
    forecast = get_forecast(city)

    if not data:
        return render_template("error.html", msg=f'Could not find "{city}". Check spelling.')

    weather_data = format_weather(data)
    daily        = format_forecast(forecast) if forecast else []
    hourly       = format_hourly(forecast)   if forecast else []

    history = session.get("history", [])
    if city.title() not in history:
        history.insert(0, city.title())
    session["history"] = history[:6]

    return render_template("weather.html", weather=weather_data, daily=daily, hourly=hourly)


# ── API endpoint: map click → coords → weather JSON ──────────────────────────
@app.route("/api/weather-by-coords")
def weather_by_coords():
    try:
        lat = float(request.args.get("lat"))
        lon = float(request.args.get("lon"))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid coordinates"}), 400

    data     = get_weather_by_coords(lat, lon)
    forecast = get_forecast_by_coords(lat, lon)

    if not data:
        return jsonify({"error": "No data found"}), 404

    weather_data = format_weather(data)
    daily        = format_forecast(forecast) if forecast else []
    hourly       = format_hourly(forecast)   if forecast else []

    city = weather_data["city"]
    history = session.get("history", [])
    if city not in history:
        history.insert(0, city)
    session["history"] = history[:6]

    return jsonify({"weather": weather_data, "daily": daily, "hourly": hourly})


@app.route("/clear-history", methods=["POST"])
def clear_history():
    session.pop("history", None)
    return ("", 204)


if __name__ == "__main__":
    app.run(debug=False)

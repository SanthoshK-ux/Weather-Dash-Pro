import sys
import traceback

try:
    from flask import Flask, render_template, request
    print("Flask import OK")
    from services.weather_api import get_weather
    print("services import OK")
    from utils.helper import format_weather
    print("utils import OK")
    
    app = Flask(__name__)
    print("Flask app created OK")
    
    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/weather", methods=["POST"])
    def weather():
        city = request.form["city"]
        data = get_weather(city)
        if data:
            weather_data = format_weather(data)
            return render_template("weather.html", weather=weather_data)
        return render_template("error.html")

    print("Routes defined OK")
    print("Starting server...")
    app.run(debug=True)
    
except Exception as e:
    print(f"ERROR: {e}")
    traceback.print_exc()
    sys.exit(1)

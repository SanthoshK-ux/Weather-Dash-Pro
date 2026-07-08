from datetime import datetime, timezone, timedelta


def format_weather(data):
    tz_offset = data.get("timezone", 0)
    local_tz = timezone(timedelta(seconds=tz_offset))

    sunrise_ts = data["sys"].get("sunrise", 0)
    sunset_ts  = data["sys"].get("sunset", 0)
    sunrise = datetime.fromtimestamp(sunrise_ts, tz=local_tz).strftime("%I:%M %p")
    sunset  = datetime.fromtimestamp(sunset_ts,  tz=local_tz).strftime("%I:%M %p")

    wind_deg = data["wind"].get("deg", 0)
    directions = ["N","NE","E","SE","S","SW","W","NW"]
    wind_dir = directions[round(wind_deg / 45) % 8]

    return {
        "city":        data["name"],
        "country":     data["sys"]["country"],
        "lat":         round(data["coord"]["lat"], 2),
        "lon":         round(data["coord"]["lon"], 2),
        "temp":        round(data["main"]["temp"], 1),
        "feels_like":  round(data["main"]["feels_like"], 1),
        "temp_min":    round(data["main"]["temp_min"], 1),
        "temp_max":    round(data["main"]["temp_max"], 1),
        "humidity":    data["main"]["humidity"],
        "pressure":    data["main"]["pressure"],
        "description": data["weather"][0]["description"].title(),
        "icon":        data["weather"][0]["icon"],
        "wind_speed":  data["wind"]["speed"],
        "wind_deg":    wind_deg,
        "wind_dir":    wind_dir,
        "visibility":  data.get("visibility", 0) // 1000,
        "clouds":      data["clouds"]["all"],
        "sunrise":     sunrise,
        "sunset":      sunset,
        "timezone":    tz_offset,
    }


def format_forecast(data):
    """Group 3-hourly forecast into daily summaries (next 5 days)."""
    from collections import defaultdict
    daily = defaultdict(list)

    for item in data["list"]:
        day = datetime.utcfromtimestamp(item["dt"]).strftime("%A")
        daily[day].append(item)

    result = []
    for day, items in list(daily.items())[:5]:
        temps  = [i["main"]["temp"] for i in items]
        icons  = [i["weather"][0]["icon"] for i in items]
        descs  = [i["weather"][0]["description"] for i in items]
        result.append({
            "day":     day,
            "temp_min": round(min(temps), 1),
            "temp_max": round(max(temps), 1),
            "icon":    icons[len(icons)//2],
            "desc":    descs[len(descs)//2].title(),
        })
    return result


def format_hourly(data):
    """Next 8 x 3hr slots for the hourly chart."""
    result = []
    for item in data["list"][:8]:
        dt = datetime.utcfromtimestamp(item["dt"])
        result.append({
            "time": dt.strftime("%I %p"),
            "temp": round(item["main"]["temp"], 1),
            "icon": item["weather"][0]["icon"],
        })
    return result

import requests

# 1. Your unique ntfy topic name (must match the app on your phone)
NTFY_TOPIC = "fog_alert_2026_egypt"

# 2. List of locations to monitor worldwide (add as many as you want)
locations = [
    {"name": "Cairo, Egypt", "lat": 30.0444, "lon": 31.2357},
    {"name": "London, UK", "lat": 51.5074, "lon": -0.1278},
    {"name": "San Francisco, USA", "lat": 37.7749, "lon": -122.4194},
]

def send_alert(title, message):
    requests.post(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=message.encode("utf-8"),
        headers={
            "Title": title,
            "Priority": "urgent",
            "Tags": "warning,fog"
        }
    )

def check_fog(loc):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={loc['lat']}&longitude={loc['lon']}"
        f"&hourly=visibility,relative_humidity_2m,temperature_2m,dew_point_2m"
        f"&forecast_days=1"
    )
    data = requests.get(url).json()

    # Check the upcoming hour
    vis = data["hourly"]["visibility"][1]            # Visibility in meters
    humidity = data["hourly"]["relative_humidity_2m"][1]
    temp = data["hourly"]["temperature_2m"][1]
    dew = data["hourly"]["dew_point_2m"][1]

    # Fog condition: low visibility (< 1000m) OR high humidity near dew point
    if vis < 1000 or (humidity >= 95 and abs(temp - dew) <= 1.5):
        msg = (
            f"Heavy fog expected in {loc['name']} in the next hour. "
            f"Visibility: {vis}m | Humidity: {humidity}%"
        )
        print("ALERT:", msg)
        send_alert("Fog Warning!", msg)
    else:
        print(f"OK - {loc['name']}: Visibility {vis}m, Humidity {humidity}%")

# Run check for all locations
for loc in locations:
    check_fog(loc)

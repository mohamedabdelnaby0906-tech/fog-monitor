import requests

# Your unique ntfy topic name (must match the app on your phone)
NTFY_TOPIC = "fog_alert_2026_egypt"

# 40 major cities across the globe (easy to add or remove)
locations = [
    # Egypt & North Africa
    {"name": "Cairo, Egypt", "lat": 30.0444, "lon": 31.2357},
    {"name": "Alexandria, Egypt", "lat": 31.2001, "lon": 29.9187},
    {"name": "Mansoura, Egypt", "lat": 31.0409, "lon": 31.3785},
    {"name": "Aswan, Egypt", "lat": 24.0889, "lon": 32.8998},
    {"name": "Casablanca, Morocco", "lat": 33.5731, "lon": -7.5898},
    {"name": "Tunis, Tunisia", "lat": 36.8065, "lon": 10.1815},
    {"name": "Algiers, Algeria", "lat": 36.7538, "lon": 3.0588},

    # Middle East
    {"name": "Riyadh, Saudi Arabia", "lat": 24.7136, "lon": 46.6753},
    {"name": "Jeddah, Saudi Arabia", "lat": 21.4858, "lon": 39.1925},
    {"name": "Dubai, UAE", "lat": 25.2048, "lon": 55.2708},
    {"name": "Doha, Qatar", "lat": 25.2854, "lon": 51.5310},
    {"name": "Kuwait City, Kuwait", "lat": 29.3759, "lon": 47.9774},
    {"name": "Amman, Jordan", "lat": 31.9454, "lon": 35.9284},
    {"name": "Baghdad, Iraq", "lat": 33.3152, "lon": 44.3661},

    # Europe
    {"name": "London, UK", "lat": 51.5074, "lon": -0.1278},
    {"name": "Paris, France", "lat": 48.8566, "lon": 2.3522},
    {"name": "Berlin, Germany", "lat": 52.5200, "lon": 13.4050},
    {"name": "Madrid, Spain", "lat": 40.4168, "lon": -3.7038},
    {"name": "Rome, Italy", "lat": 41.9028, "lon": 12.4964},
    {"name": "Amsterdam, Netherlands", "lat": 52.3676, "lon": 4.9041},
    {"name": "Zurich, Switzerland", "lat": 47.3769, "lon": 8.5417},
    {"name": "Vienna, Austria", "lat": 48.2082, "lon": 16.3738},
    {"name": "Istanbul, Turkey", "lat": 41.0082, "lon": 28.9784},
    {"name": "Moscow, Russia", "lat": 55.7558, "lon": 37.6173},

    # Americas
    {"name": "New York, USA", "lat": 40.7128, "lon": -74.0060},
    {"name": "San Francisco, USA", "lat": 37.7749, "lon": -122.4194},
    {"name": "Chicago, USA", "lat": 41.8781, "lon": -87.6298},
    {"name": "Miami, USA", "lat": 25.7617, "lon": -80.1918},
    {"name": "Toronto, Canada", "lat": 43.6532, "lon": -79.3832},
    {"name": "Mexico City, Mexico", "lat": 19.4326, "lon": -99.1332},
    {"name": "Sao Paulo, Brazil", "lat": -23.5505, "lon": -46.6333},
    {"name": "Buenos Aires, Argentina", "lat": -34.6037, "lon": -58.3816},

    # Asia & Oceania
    {"name": "Tokyo, Japan", "lat": 35.6762, "lon": 139.6503},
    {"name": "Seoul, South Korea", "lat": 37.5665, "lon": 126.9780},
    {"name": "Beijing, China", "lat": 39.9042, "lon": 116.4074},
    {"name": "Delhi, India", "lat": 28.7041, "lon": 77.1025},
    {"name": "Singapore", "lat": 1.3521, "lon": 103.8198},
    {"name": "Bangkok, Thailand", "lat": 13.7563, "lon": 100.5018},
    {"name": "Sydney, Australia", "lat": -33.8688, "lon": 151.2093},

    # Sub-Saharan Africa
    {"name": "Johannesburg, South Africa", "lat": -26.2041, "lon": 28.0473},
    {"name": "Lagos, Nigeria", "lat": 6.5244, "lon": 3.3792},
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

# Collect all alerts in one list to send ONE combined message
alerts = []

for loc in locations:
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={loc['lat']}&longitude={loc['lon']}"
        f"&hourly=visibility,relative_humidity_2m,temperature_2m,dew_point_2m"
        f"&forecast_days=1"
    )
    try:
        data = requests.get(url, timeout=10).json()
        vis = data["hourly"]["visibility"][1]
        humidity = data["hourly"]["relative_humidity_2m"][1]
        temp = data["hourly"]["temperature_2m"][1]
        dew = data["hourly"]["dew_point_2m"][1]

        if vis < 1000 or (humidity >= 95 and abs(temp - dew) <= 1.5):
            alert_line = f"- {loc['name']}: Vis {vis}m | Hum {humidity}%"
            alerts.append(alert_line)
            print("ALERT:", alert_line)
        else:
            print(f"OK - {loc['name']}: Vis {vis}m | Hum {humidity}%")
    except Exception as e:
        print(f"Error checking {loc['name']}: {e}")

# Send ONE combined notification if any city has fog danger
if alerts:
    title = f"Fog Alert: {len(alerts)} City(s) Affected!"
    message = "\n".join(alerts)
    send_alert(title, message)
    print("\nSent combined alert to ntfy!")
else:
    print("\nAll monitored cities are clear.")

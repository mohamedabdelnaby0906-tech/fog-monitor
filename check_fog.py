import requests

# Your unique ntfy topic name (must match the app on your phone)
NTFY_TOPIC = "fog_alert_2026_egypt"

# 200 major cities across the globe
locations = [
    # Egypt & North Africa (20)
    {"name": "Cairo, Egypt", "lat": 30.0444, "lon": 31.2357},
    {"name": "Alexandria, Egypt", "lat": 31.2001, "lon": 29.9187},
    {"name": "Giza, Egypt", "lat": 30.0131, "lon": 31.2089},
    {"name": "Mansoura, Egypt", "lat": 31.0409, "lon": 31.3785},
    {"name": "Tanta, Egypt", "lat": 30.7865, "lon": 31.0004},
    {"name": "Port Said, Egypt", "lat": 31.2653, "lon": 32.3019},
    {"name": "Suez, Egypt", "lat": 29.9668, "lon": 32.5498},
    {"name": "Ismailia, Egypt", "lat": 30.5965, "lon": 32.2715},
    {"name": "Asyut, Egypt", "lat": 27.1810, "lon": 31.1837},
    {"name": "Luxor, Egypt", "lat": 25.6872, "lon": 32.6396},
    {"name": "Aswan, Egypt", "lat": 24.0889, "lon": 32.8998},
    {"name": "Sharm El Sheikh, Egypt", "lat": 27.9158, "lon": 34.3299},
    {"name": "Hurghada, Egypt", "lat": 27.2579, "lon": 33.8116},
    {"name": "Casablanca, Morocco", "lat": 33.5731, "lon": -7.5898},
    {"name": "Rabat, Morocco", "lat": 34.0209, "lon": -6.8416},
    {"name": "Marrakech, Morocco", "lat": 31.6295, "lon": -7.9811},
    {"name": "Tunis, Tunisia", "lat": 36.8065, "lon": 10.1815},
    {"name": "Algiers, Algeria", "lat": 36.7538, "lon": 3.0588},
    {"name": "Oran, Algeria", "lat": 35.6971, "lon": -0.6308},
    {"name": "Tripoli, Libya", "lat": 32.8872, "lon": 13.1913},

    # Middle East (20)
    {"name": "Riyadh, Saudi Arabia", "lat": 24.7136, "lon": 46.6753},
    {"name": "Jeddah, Saudi Arabia", "lat": 21.4858, "lon": 39.1925},
    {"name": "Mecca, Saudi Arabia", "lat": 21.3891, "lon": 39.8579},
    {"name": "Medina, Saudi Arabia", "lat": 24.5247, "lon": 39.5692},
    {"name": "Dammam, Saudi Arabia", "lat": 26.4207, "lon": 50.0888},
    {"name": "Dubai, UAE", "lat": 25.2048, "lon": 55.2708},
    {"name": "Abu Dhabi, UAE", "lat": 24.4539, "lon": 54.3773},
    {"name": "Sharjah, UAE", "lat": 25.3463, "lon": 55.4209},
    {"name": "Doha, Qatar", "lat": 25.2854, "lon": 51.5310},
    {"name": "Kuwait City, Kuwait", "lat": 29.3759, "lon": 47.9774},
    {"name": "Manama, Bahrain", "lat": 26.2285, "lon": 50.5860},
    {"name": "Muscat, Oman", "lat": 23.5880, "lon": 58.3829},
    {"name": "Amman, Jordan", "lat": 31.9454, "lon": 35.9284},
    {"name": "Beirut, Lebanon", "lat": 33.8938, "lon": 35.5018},
    {"name": "Damascus, Syria", "lat": 33.5138, "lon": 36.2765},
    {"name": "Baghdad, Iraq", "lat": 33.3152, "lon": 44.3661},
    {"name": "Basra, Iraq", "lat": 30.5085, "lon": 47.7804},
    {"name": "Tehran, Iran", "lat": 35.6892, "lon": 51.3890},
    {"name": "Sanaa, Yemen", "lat": 15.3694, "lon": 44.1910},
    {"name": "Ankara, Turkey", "lat": 39.9334, "lon": 32.8597},

    #

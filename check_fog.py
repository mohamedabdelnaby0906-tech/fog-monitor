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

    # Europe (45)
    {"name": "London, UK", "lat": 51.5074, "lon": -0.1278},
    {"name": "Manchester, UK", "lat": 53.4808, "lon": -2.2426},
    {"name": "Birmingham, UK", "lat": 52.4862, "lon": -1.8904},
    {"name": "Edinburgh, UK", "lat": 55.9533, "lon": -3.1883},
    {"name": "Dublin, Ireland", "lat": 53.3498, "lon": -6.2603},
    {"name": "Paris, France", "lat": 48.8566, "lon": 2.3522},
    {"name": "Lyon, France", "lat": 45.7640, "lon": 4.8357},
    {"name": "Marseille, France", "lat": 43.2965, "lon": 5.3698},
    {"name": "Berlin, Germany", "lat": 52.5200, "lon": 13.4050},
    {"name": "Munich, Germany", "lat": 48.1351, "lon": 11.5820},
    {"name": "Frankfurt, Germany", "lat": 50.1109, "lon": 8.6821},
    {"name": "Hamburg, Germany", "lat": 53.5511, "lon": 9.9937},
    {"name": "Madrid, Spain", "lat": 40.4168, "lon": -3.7038},
    {"name": "Barcelona, Spain", "lat": 41.3874, "lon": 2.1686},
    {"name": "Seville, Spain", "lat": 37.3891, "lon": -5.9845},
    {"name": "Lisbon, Portugal", "lat": 38.7223, "lon": -9.1393},
    {"name": "Porto, Portugal", "lat": 41.1579, "lon": -8.6291},
    {"name": "Rome, Italy", "lat": 41.9028, "lon": 12.4964},
    {"name": "Milan, Italy", "lat": 45.4642, "lon": 9.1900},
    {"name": "Naples, Italy", "lat": 40.8518, "lon": 14.2681},
    {"name": "Venice, Italy", "lat": 45.4408, "lon": 12.3155},
    {"name": "Amsterdam, Netherlands", "lat": 52.3676, "lon": 4.9041},
    {"name": "Rotterdam, Netherlands", "lat": 51.9244, "lon": 4.4777},
    {"name": "Brussels, Belgium", "lat": 50.8503, "lon": 4.3517},
    {"name": "Zurich, Switzerland", "lat": 47.3769, "lon": 8.5417},
    {"name": "Geneva, Switzerland", "lat": 46.2044, "lon": 6.1432},
    {"name": "Vienna, Austria", "lat": 48.2082, "lon": 16.3738},
    {"name": "Prague, Czechia", "lat": 50.0755, "lon": 14.4378},
    {"name": "Warsaw, Poland", "lat": 52.2297, "lon": 21.0122},
    {"name": "Krakow, Poland", "lat": 50.0647, "lon": 19.9450},
    {"name": "Budapest, Hungary", "lat": 47.4979, "lon": 19.0402},
    {"name": "Bucharest, Romania", "lat": 44.4268, "lon": 26.1025},
    {"name": "Sofia, Bulgaria", "lat": 42.6977, "lon": 23.3219},
    {"name": "Belgrade, Serbia", "lat": 44.7866, "lon": 20.4489},
    {"name": "Zagreb, Croatia", "lat": 45.8150, "lon": 15.9819},
    {"name": "Athens, Greece", "lat": 37.9838, "lon": 23.7275},
    {"name": "Stockholm, Sweden", "lat": 59.3293, "lon": 18.0686},
    {"name": "Oslo, Norway", "lat": 59.9139, "lon": 10.7522},
    {"name": "Copenhagen, Denmark", "lat": 55.6761, "lon": 12.5683},
    {"name": "Helsinki, Finland", "lat": 60.1699, "lon": 24.9384},
    {"name": "Reykjavik, Iceland", "lat": 64.1466, "lon": -21.9426},
    {"name": "Istanbul, Turkey", "lat": 41.0082, "lon": 28.9784},
    {"name": "Moscow, Russia", "lat": 55.7558, "lon": 37.6173},
    {"name": "Saint Petersburg, Russia", "lat": 59.9343, "lon": 30.3351},
    {"name": "Kyiv, Ukraine", "lat": 50.4501, "lon": 30.5234},

    # North America (30)
    {"name": "New York, USA", "lat": 40.7128, "lon": -74.0060},
    {"name": "Los Angeles, USA", "lat": 34.0522, "lon": -118.2437},
    {"name": "San Francisco, USA", "lat": 37.7749, "lon": -122.4194},
    {"name": "Chicago, USA", "lat": 41.8781, "lon": -87.6298},
    {"name": "Houston, USA", "lat": 29.7604, "lon": -95.3698},
    {"name": "Phoenix, USA", "lat": 33.4484, "lon": -112.0740},
    {"name": "Philadelphia, USA", "lat": 39.9526, "lon": -75.1652},
    {"name": "San Antonio, USA", "lat": 29.4241, "lon": -98.4936},
    {"name": "San Diego, USA", "lat": 32.7157, "lon": -117.1611},
    {"name": "Dallas, USA", "lat": 32.7767, "lon": -96.7970},
    {"name": "Austin, USA", "lat": 30.2672, "lon": -97.7431},
    {"name": "Miami, USA", "lat": 25.7617, "lon": -80.1918},
    {"name": "Atlanta, USA", "lat": 33.7490, "lon": -84.3880},
    {"name": "Boston, USA", "lat": 42.3601, "lon": -71.0589},
    {"name": "Washington DC, USA", "lat": 38.9072, "lon": -77.0369},
    {"name": "Seattle, USA", "lat": 47.6062, "lon": -122.3321},
    {"name": "Denver, USA", "lat": 39.7392, "lon": -104.9903},
    {"name": "Las Vegas, USA", "lat": 36.1699, "lon": -115.1398},
    {"name": "Detroit, USA", "lat": 42.3314, "lon": -83.0458},
    {"name": "Toronto, Canada", "lat": 43.6532, "lon": -79.3832},
    {"name": "Montreal, Canada", "lat": 45.5017, "lon": -73.5673},
    {"name": "Vancouver, Canada", "lat": 49.2827, "lon": -123.1207},
    {"name": "Calgary, Canada", "lat": 51.0447, "lon": -114.0719},
    {"name": "Ottawa, Canada", "lat": 45.4215, "lon": -75.6972},
    {"name": "Mexico City, Mexico", "lat": 19.4326, "lon": -99.1332},
    {"name": "Guadalajara, Mexico", "lat": 20.6597, "lon": -103.3496},
    {"name": "Monterrey, Mexico", "lat": 25.6866, "lon": -100.3161},
    {"name": "Havana, Cuba", "lat": 23.1136, "lon": -82.3666},
    {"name": "Panama City, Panama", "lat": 8.9824, "lon": -79.5199},
    {"name": "San Jose, Costa Rica", "lat": 9.9281, "lon": -84.0907},

    # South America (15)
    {"name": "Sao Paulo, Brazil", "lat": -23.5505, "lon": -46.6333},
    {"name": "Rio de Janeiro, Brazil", "lat": -22.9068, "lon": -43.1729},
    {"name": "Brasilia, Brazil", "lat": -15.7975, "lon": -47.8919},
    {"name": "Salvador, Brazil", "lat": -12.9777, "lon": -38.5016},
    {"name": "Buenos Aires, Argentina", "lat": -34.6037, "lon": -58.3816},
    {"name": "Cordoba, Argentina", "lat": -31.4201, "lon": -64.1888},
    {"name": "Santiago, Chile", "lat": -33.4489, "lon": -70.6693},
    {"name": "Lima, Peru", "lat": -12.0464, "lon": -77.0428},
    {"name": "Bogota, Colombia", "lat": 4.7110, "lon": -74.0721},
    {"name": "Medellin, Colombia", "lat": 6.2442, "lon": -75.5812},
    {"name": "Caracas, Venezuela", "lat": 10.4806, "lon": -66.9036},
    {"name": "Quito, Ecuador", "lat": -0.1807, "lon": -78.4678},
    {"name": "La Paz, Bolivia", "lat": -16.4897, "lon": -68.1193},
    {"name": "Montevideo, Uruguay", "lat": -34.9011, "lon": -56.1645},
    {"name": "Asuncion, Paraguay", "lat": -25.2637, "lon": -57.5759},

    # Asia (45)
    {"name": "Tokyo, Japan", "lat": 35.6762, "lon": 139.6503},
    {"name": "Osaka, Japan", "lat": 34.6937, "lon": 135.5023},
    {"name": "Kyoto, Japan", "lat": 35.0116, "lon": 135.7681},
    {"name": "Sapporo, Japan", "lat": 43.0618, "lon": 141.3545},
    {"name": "Fukuoka, Japan", "lat": 33.5902, "lon": 130.4017},
    {"name": "Seoul, South Korea", "lat": 37.5665, "lon": 126.9780},
    {"name": "Busan, South Korea", "lat": 35.1796, "lon": 129.0756},
    {"name": "Beijing, China", "lat": 39.9042, "lon": 116.4074},
    {"name": "Shanghai, China", "lat": 31.2304, "lon": 121.4737},
    {"name": "Guangzhou, China", "lat": 23.1291, "lon": 113.2644},
    {"name": "Shenzhen, China", "lat": 22.5431, "lon": 114.0579},
    {"name": "Chengdu, China", "lat": 30.5728, "lon": 104.0668},
    {"name": "Wuhan, China", "lat": 30.5928, "lon": 114.3055},
    {"name": "Chongqing, China", "lat": 29.4316, "lon": 106.9123},
    {"name": "Hong Kong", "lat": 22.3193, "lon": 114.1694},
    {"name": "Taipei, Taiwan", "lat": 25.0330, "lon": 121.5654},
    {"name": "Delhi, India", "lat": 28.7041, "lon": 77.1025},
    {"name": "Mumbai, India", "lat": 19.0760, "lon": 72.8777},
    {"name": "Bangalore, India", "lat": 12.9716, "lon": 77.5946},
    {"name": "Kolkata, India", "lat": 22.5726, "lon": 88.3639},
    {"name": "Chennai, India", "lat": 13.0827, "lon": 80.2707},
    {"name": "Hyderabad, India", "lat": 17.3850, "lon": 78.4867},
    {"name": "Pune, India", "lat": 18.5204, "lon": 73.8567},
    {"name": "Ahmedabad, India", "lat": 23.0225, "lon": 72.5714},
    {"name": "Karachi, Pakistan", "lat": 24.8607, "lon": 67.0011},
    {"name": "Lahore, Pakistan", "lat": 31.5204, "lon": 74.3587},
    {"name": "Islamabad, Pakistan", "lat": 33.6844, "lon": 73.0479},
    {"name": "Dhaka, Bangladesh", "lat": 23.8103, "lon": 90.4125},
    {"name": "Colombo, Sri Lanka", "lat": 6.9271, "lon": 79.8612},
    {"name": "Kathmandu, Nepal", "lat": 27.7172, "lon": 85.3240},
    {"name": "Singapore", "lat": 1.3521, "lon": 103.8198},
    {"name": "Kuala Lumpur, Malaysia", "lat": 3.1390, "lon": 101.6869},
    {"name": "Bangkok, Thailand", "lat": 13.7563, "lon": 100.5018},
    {"name": "Chiang Mai, Thailand", "lat": 18.7883, "lon": 98.9853},
    {"name": "Jakarta, Indonesia", "lat": -6.2088, "lon": 106.8456},
    {"name": "Surabaya, Indonesia", "lat": -7.2575, "lon": 112.7521},
    {"name": "Manila, Philippines", "lat": 14.5995, "lon": 120.9842},
    {"name": "Cebu, Philippines", "lat": 10.3157, "lon": 123.8854},
    {"name": "Hanoi, Vietnam", "lat": 21.0285, "lon": 105.8542},
    {"name": "Ho Chi Minh City, Vietnam", "lat": 10.8231, "lon": 106.6297},
    {"name": "Phnom Penh, Cambodia", "lat": 11.5564, "lon": 104.9282},
    {"name": "Yangon, Myanmar", "lat": 16.8409, "lon": 96.1735},
    {"name": "Tashkent, Uzbekistan", "lat": 41.2995, "lon": 69.2401},
    {"name": "Almaty, Kazakhstan", "lat": 43.2220, "lon": 76.8512},
    {"name": "Baku, Azerbaijan", "lat": 40.4093, "lon": 49.8671},

    # Oceania & Sub-Saharan Africa (25)
    {"name": "Sydney, Australia", "lat": -33.8688, "lon": 151.2093},
    {"name": "Melbourne, Australia", "lat": -37.8136, "lon": 144.9631},
    {"name": "Brisbane, Australia", "lat": -27.4698, "lon": 153.0251},
    {"name": "Perth, Australia", "lat": -31.9505, "lon": 115.8605},
    {"name": "Adelaide, Australia", "lat": -34.9285, "lon": 138.6007},
    {"name": "Auckland, New Zealand", "lat": -36.8485, "lon": 174.7633},
    {"name": "Wellington, New Zealand", "lat": -41.2865, "lon": 174.7762},
    {"name": "Johannesburg, South Africa", "lat": -26.2041, "lon": 28.0473},
    {"name": "Cape Town, South Africa", "lat": -33.9249, "lon": 18.4241},
    {"name": "Durban, South Africa", "lat": -29.8587, "lon": 31.0218},
    {"name": "Lagos, Nigeria", "lat": 6.5244, "lon": 3.3792},
    {"name": "Abuja, Nigeria", "lat": 9.0765, "lon": 7.3986},
    {"name": "Nairobi, Kenya", "lat": -1.2921, "lon": 36.8219},
    {"name": "Mombasa, Kenya", "lat": -4.0435, "lon": 39.6682},
    {"name": "Addis Ababa, Ethiopia", "lat": 9.0320, "lon": 38.7469},
    {"name": "Accra, Ghana", "lat": 5.6037, "lon": -0.1870},
    {"name": "Dakar, Senegal", "lat": 14.7167, "lon": -17.4677},
    {"name": "Abidjan, Ivory Coast", "lat": 5.3600, "lon": -4.0083},
    {"name": "Dar es Salaam, Tanzania", "lat": -6.7924, "lon": 39.2083},
    {"name": "Kampala, Uganda", "lat": 0.3476, "lon": 32.5825},
    {"name": "Kigali, Rwanda", "lat": -1.9441, "lon": 30.0619},
    {"name": "Kinshasa, DR Congo", "lat": -4.4419, "lon": 15.2663},
    {"name": "Luanda, Angola", "lat": -8.8390, "lon": 13.2894},
    {"name": "Harare, Zimbabwe", "lat": -17.8252, "lon": 31.0335},
    {"name": "Khartoum, Sudan", "lat": 15.5007, "lon": 32.5599},
]

def send_alert(title, message):
    requests.post(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=message.encode("utf-8"),
        headers={
            "Title": title,
            "Priority": "urgent",
            "Tags": "warning,fog,wind_face,mask"
        }
    )

# Process cities in batches of 50 to avoid API rate limits and run in seconds
BATCH_SIZE = 50
alerts = []

for i in range(0, len(locations), BATCH_SIZE):
    batch = locations[i:i + BATCH_SIZE]
    lats = ",".join(str(loc["lat"]) for loc in batch)
    lons = ",".join(str(loc["lon"]) for loc in batch)

    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lats}&longitude={lons}"
        f"&hourly=visibility,relative_humidity_2m,temperature_2m,dew_point_2m,wind_gusts_10m,weather_code"
        f"&forecast_days=1"
    )
    air_url = (
        f"https://air-quality-api.open-meteo.com/v1/air-quality?"
        f"latitude={lats}&longitude={lons}"
        f"&hourly=pm2_5&forecast_days=1"
    )

    try:
        w_resp = requests.get(weather_url, timeout=20).json()
        a_resp = requests.get(air_url, timeout=20).json()

        # Ensure responses are lists even if a batch has 1 city
        w_list = w_resp if isinstance(w_resp, list) else [w_resp]
        a_list = a_resp if isinstance(a_resp, list) else [a_resp]

        for loc, w_data, a_data in zip(batch, w_list, a_list):
            w = w_data.get("hourly", {})
            a = a_data.get("hourly", {})

            vis = w.get("visibility", [None, None])[1]
            humidity = w.get("relative_humidity_2m", [None, None])[1]
            temp = w.get("temperature_2m", [None, None])[1]
            dew = w.get("dew_point_2m", [None, None])[1]
            wind_gust = w.get("wind_gusts_10m", [None, None])[1]
            code = w.get("weather_code", [None, None])[1]
            pm25 = a.get("pm2_5", [None, None])[1]

            hazards = []

            # 1. Fog danger
            if (vis is not None and vis < 1000) or (
                humidity is not None and temp is not None and dew is not None
                and humidity >= 95 and abs(temp - dew) <= 1.5
            ):
                hazards.append(f"Fog (Vis {vis}m, Hum {humidity}%)")

            # 2. Storm / High wind danger
            if code in (95, 96, 99) or (wind_gust is not None and wind_gust >= 60):
                hazards.append(f"Storm/Wind ({wind_gust} km/h)")

            # 3. High air pollution danger
            if pm25 is not None and pm25 >= 75:
                hazards.append(f"Pollution (PM2.5: {pm25})")

            if hazards:
                alert_line = f"- {loc['name']}: " + " | ".join(hazards)
                alerts.append(alert_line)
                print("ALERT:", alert_line)
            else:
                print(f"OK - {loc['name']}: Vis {vis}m | Wind {wind_gust} km/h | PM2.5 {pm25}")

    except Exception as e:
        print(f"Error checking batch starting at index {i}: {e}")

# Send ONE combined notification if any city has any hazard
if alerts:
    title = f"Global Hazard Alert: {len(alerts)} City(s)!"
    message = "\n".join(alerts)
    send_alert(title, message)
    print(f"\nSent combined alert for {len(alerts)} city(s) to ntfy!")
else:
    print("\nAll 200 monitored cities are clear.")

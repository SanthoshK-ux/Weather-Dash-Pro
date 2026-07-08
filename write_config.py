#!/usr/bin/env python3
with open('config.py', 'w') as f:
    f.write('API_KEY = "test_demo_key"\n')
    f.write('BASE_URL = "https://api.openweathermap.org/data/2.5/weather"\n')
print("Config file written successfully")

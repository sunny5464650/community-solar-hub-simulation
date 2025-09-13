import requests
import random
import time

API_KEY = '95BM722T1JVT3Z3J'
URL = 'https://api.thingspeak.com/update'

def send_data():
    while True:
        solar_voltage = round(18.5 + random.uniform(-1, 1), 2)
        solar_current = round(3.2 + random.uniform(-0.5, 0.5), 2)
        battery_voltage = round(12.4 + random.uniform(-0.5, 0.5), 2)
        battery_percent = round(70 + random.uniform(-5, 5), 2)
        load_current = round(2.5 + random.uniform(-0.5, 0.5), 2)

        payload = {
            'api_key': API_KEY,
            'field1': solar_voltage,
            'field2': solar_current,
            'field3': battery_voltage,
            'field4': battery_percent,
            'field5': load_current
        }

        response = requests.get(URL, params=payload)
        if response.status_code == 200:
            print("Data sent successfully!")
        else:
            print("Failed to send data.")

        time.sleep(5)

if __name__ == "__main__":
    send_data()

import paho.mqtt.client as mqtt
import time
import random
import os
import json

class Sensor:
    def __init__(self, name, sensor_type, interval):
        self.name = name
        self.sensor_type = sensor_type
        self.interval = float(interval)
        self.birth_day = 30

    def generate_value(self):
        pass

class TempSensor(Sensor):
    def generate_value(self):
        return round(random.uniform(20, 25) + (self.birth_day / 10), 2)

class PressSensor(Sensor):
    def generate_value(self):
        return round(random.uniform(100, 110) + self.birth_day, 2)

class CurrentSensor(Sensor):
    def generate_value(self):
        return round(random.uniform(5, 10) * (self.birth_day / 30), 2)

class VibrationSensor(Sensor):
    def generate_value(self):
        return round(random.uniform(0, 2) + (self.birth_day % 5), 2)

if __name__ == "__main__":
    S_NAME = os.getenv("SENSOR_NAME", "default")
    S_TYPE = os.getenv("SENSOR_TYPE", "temperature")
    S_INTERVAL = os.getenv("SENSOR_INTERVAL", 2)
    BROKER_IP = os.getenv("BROKER_IP", "192.168.30.1")

    sensors = {
        "temperature": TempSensor,
        "pressure": PressSensor,
        "current": CurrentSensor,
        "vibration": VibrationSensor
    }

    sensor_obj = sensors.get(S_TYPE, TempSensor)(S_NAME, S_TYPE, S_INTERVAL)
    client = mqtt.Client()

    try:
        client.connect(BROKER_IP, 1883)
    except:
        print("Ошибка подключения к брокеру")
        exit(1)

    while True:
        val = sensor_obj.generate_value()
        payload = json.dumps({"name": S_NAME, "value": val})
        client.publish(f"sensor/{S_TYPE}", payload)
        print(f"[{S_NAME}] Sent: {payload}")
        time.sleep(sensor_obj.interval)
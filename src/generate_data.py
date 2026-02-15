import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

from config import DATA_PATH


def generate_space_mission_data(rows=2000):
    print("🚀 Generating Space Mission Dataset...")

    data = []
    start_date = datetime.now() - timedelta(days=rows)

    for i in range(rows):
        launch_date = start_date + timedelta(days=i)

        rocket_mass = random.uniform(200000, 800000)  # kg
        fuel_level = random.uniform(60, 100)          # %
        temperature = random.uniform(-20, 45)         # Celsius
        wind_speed = random.uniform(0, 40)            # km/h
        humidity = random.uniform(10, 90)             # %
        system_health = random.uniform(50, 100)       # %

        payload_weight = random.uniform(2000, 50000)  # kg
        engine_vibration = random.uniform(0.1, 5.0)   # vibration index
        oxygen_pressure = random.uniform(70, 120)     # psi
        mission_distance = random.uniform(300, 5000)  # km

        # Failure probability logic (synthetic)
        risk_score = 0

        if fuel_level < 75:
            risk_score += 2
        if wind_speed > 25:
            risk_score += 2
        if temperature < -5 or temperature > 35:
            risk_score += 1
        if system_health < 70:
            risk_score += 3
        if payload_weight > 35000:
            risk_score += 2
        if engine_vibration > 3.5:
            risk_score += 3
        if oxygen_pressure < 85:
            risk_score += 2

        # Add randomness
        risk_score += random.choice([0, 0, 1, 2])

        failure = 1 if risk_score >= 7 else 0

        data.append([
            launch_date.strftime("%Y-%m-%d"),
            rocket_mass,
            payload_weight,
            fuel_level,
            temperature,
            wind_speed,
            humidity,
            system_health,
            engine_vibration,
            oxygen_pressure,
            mission_distance,
            failure
        ])

    df = pd.DataFrame(data, columns=[
        "launch_date",
        "rocket_mass",
        "payload_weight",
        "fuel_level",
        "temperature",
        "wind_speed",
        "humidity",
        "system_health",
        "engine_vibration",
        "oxygen_pressure",
        "mission_distance",
        "failure"
    ])

    df.to_csv(DATA_PATH, index=False)
    print("✅ Space mission dataset saved at:", DATA_PATH)


if __name__ == "__main__":
    generate_space_mission_data()

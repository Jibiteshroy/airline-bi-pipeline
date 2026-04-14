import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# Real-world Emirates routes and fleet
routes = ["DXB-LHR", "DXB-JFK", "DXB-SYD", "DXB-BOM", "DXB-SIN"]
aircrafts = ["A380", "B777", "A350"]

data = []

# Generate 1,000 realistic flight records
for i in range(1000):
    departure_time = fake.date_time_between(start_date='-30d', end_date='now')
    delay = random.randint(0, 120)
    
    record = {
        "flight_id": f"EK{random.randint(100,999)}",
        "route": random.choice(routes),
        "aircraft": random.choice(aircrafts),
        "departure_time": departure_time,
        "arrival_time": departure_time + timedelta(hours=random.randint(6,14)),
        "delay_minutes": delay,
        "ticket_price": random.randint(200, 2000),
        "passengers": random.randint(100, 350)
    }

    # Business Logic: Revenue = Price * Passengers
    record["revenue"] = record["ticket_price"] * record["passengers"]

    data.append(record)

# Convert to a DataFrame and save as CSV
df = pd.DataFrame(data)
df.to_csv("data/flights.csv", index=False)

print("✅ Data Generated - Check your 'data' folder for flights.csv")
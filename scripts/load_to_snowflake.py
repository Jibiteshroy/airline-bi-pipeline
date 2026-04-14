import pandas as pd
import snowflake.connector

print("Connecting to Snowflake...")

# ⚠️ YOU MUST UPDATE THESE THREE LINES ⚠️
conn = snowflake.connector.connect(
    user='JIBITESHROY',
    password='<YOUR_SNOWFLAKE_PASSWORD>',
    account='XTSQPAR-KG97165',  # e.g., 'xy12345.us-east-1'
    database='airline_db',
    schema='raw_data'
)

cursor = conn.cursor()
df = pd.read_csv("data/flights.csv")

print("Uploading 1,000 flight records. This might take a minute...")

# We loop through the CSV and insert row by row
for _, row in df.iterrows():
    cursor.execute(f"""
        INSERT INTO flights_raw VALUES (
            '{row.flight_id}',
            '{row.route}',
            '{row.aircraft}',
            '{row.departure_time}',
            '{row.arrival_time}',
            {row.delay_minutes},
            {row.ticket_price},
            {row.passengers},
            {row.revenue}
        )
    """)

print("✅ Data Loaded to Snowflake Successfully!")
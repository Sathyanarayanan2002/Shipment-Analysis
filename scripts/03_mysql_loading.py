
import pandas as pd
import mysql.connector
from getpass import getpass

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/cleaned_shipments.csv",
    encoding="utf-8"
)

# Select required columns
columns = {
    "Order Item Id": "order_item_id",
    "Order Id": "order_id",
    "Delivery Status": "delivery_status",
    "Shipping Mode": "shipping_mode",
    "Order City": "order_city",
    "Order Region": "order_region",
    "Latitude": "latitude",
    "Longitude": "longitude",
    "Days for shipping (real)": "actual_shipping_days",
    "Days for shipment (scheduled)": "scheduled_shipping_days",
    "Delivery_Delay_Days": "delivery_delay_days",
    "Delay_Category": "delay_category",
    "Is_Delayed": "is_delayed",
    "order date (DateOrders)": "order_date",
    "shipping date (DateOrders)": "shipping_date"
}

data = df[list(columns.keys())].rename(columns=columns)

# Convert data types
for col in ["order_date", "shipping_date"]:
    data[col] = pd.to_datetime(data[col], errors="coerce")

# Connect to MySQL
password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="shipment_analysis"
)

cursor = connection.cursor()

# Clear previous data for safe reruns
cursor.execute("TRUNCATE TABLE shipments")

query = """
INSERT INTO shipments (
    order_item_id, order_id, delivery_status,
    shipping_mode, order_city, order_region,
    latitude, longitude, actual_shipping_days,
    scheduled_shipping_days, delivery_delay_days,
    delay_category, is_delayed, order_date, shipping_date
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

def convert_value(value):
    if pd.isna(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()
    if hasattr(value, "item"):
        return value.item()
    return value

records = [
    tuple(convert_value(v) for v in row)
    for row in data.itertuples(index=False, name=None)
]

# Insert in batches
batch_size = 1000

for i in range(0, len(records), batch_size):
    batch = records[i:i + batch_size]
    cursor.executemany(query, batch)
    connection.commit()
    print(f"Inserted {min(i + batch_size, len(records))} records")

# Verify record count
cursor.execute("SELECT COUNT(*) FROM shipments")
print("\nTotal records in MySQL:", cursor.fetchone()[0])

cursor.close()
connection.close()

print("\nMySQL loading completed successfully!")

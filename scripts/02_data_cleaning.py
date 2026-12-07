
import pandas as pd
import os

# Load original dataset
df = pd.read_csv(
    "data/DataCoSupplyChainDataset.csv",
    encoding="latin1"
)

print("Original records:", len(df))

# 1. Remove unnecessary and sensitive columns
remove_columns = [
    "Customer Email",
    "Customer Password",
    "Customer Fname",
    "Customer Lname",
    "Customer Street",
    "Customer Zipcode",
    "Customer City",
    "Customer State",
    "Customer Country",
    "Order Zipcode",
    "Product Description",
    "Product Image"
]

df.drop(columns=remove_columns, inplace=True)

# 2. Remove exact duplicate rows
df.drop_duplicates(inplace=True)

# 3. Handle missing values
df["Customer Id"] = df["Customer Id"].astype("int64")

# 4. Convert date columns
df["order date (DateOrders)"] = pd.to_datetime(
    df["order date (DateOrders)"],
    errors="coerce"
)

df["shipping date (DateOrders)"] = pd.to_datetime(
    df["shipping date (DateOrders)"],
    errors="coerce"
)

# 5. Validate coordinates
df["Invalid_Coordinates"] = (
    (df["Latitude"] < -90) |
    (df["Latitude"] > 90) |
    (df["Longitude"] < -180) |
    (df["Longitude"] > 180)
)

# 6. Calculate delivery delay
df["Delivery_Delay_Days"] = (
    df["Days for shipping (real)"] -
    df["Days for shipment (scheduled)"]
)

# 7. Create delay classification
df["Delay_Category"] = df["Delivery_Delay_Days"].apply(
    lambda x: "Delayed" if x > 0
    else "On Time" if x == 0
    else "Early"
)

# 8. Create delayed shipment flag
df["Is_Delayed"] = (
    df["Delivery_Delay_Days"] > 0
).astype(int)

# 9. Validate order item IDs
df["Invalid_Order_Item_ID"] = df["Order Item Id"].isna()

# 10. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/cleaned_shipments.csv",
    index=False
)

# Final report
print("\nDATA CLEANING COMPLETED")
print("Final records:", len(df))
print("Final columns:", len(df.columns))

print("\nDelay Categories:")
print(df["Delay_Category"].value_counts())

print("\nMissing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nInvalid Coordinates:",
      df["Invalid_Coordinates"].sum())

print("\nDelayed Records:", df["Is_Delayed"].sum())

print("\nCleaned dataset saved successfully!")

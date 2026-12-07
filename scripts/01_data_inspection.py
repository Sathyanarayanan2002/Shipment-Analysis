
import pandas as pd

# Load the complete dataset
file_path = "data/DataCoSupplyChainDataset.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("DATASET LOADED SUCCESSFULLY")

# Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Column information
print("\nColumn Names:")
print(df.columns.tolist())

# First five records
print("\nDataset Preview:")
print(df.head())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Duplicate records
print("\nExact Duplicate Rows:", df.duplicated().sum())

# Duplicate shipment item IDs
print(
    "Duplicate Order Item IDs:",
    df["Order Item Id"].duplicated().sum()
)

# Delivery status analysis
print("\nDelivery Status:")
print(df["Delivery Status"].value_counts())

# Shipping mode analysis
print("\nShipping Modes:")
print(df["Shipping Mode"].value_counts())

print("\nInspection Completed!")

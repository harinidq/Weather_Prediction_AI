import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/weatherHistory.csv")

print("="*60)
print("WEATHER DATASET LOADED")
print("="*60)

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Convert date
df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc=True)

# Create new columns
df["Year"] = df["Formatted Date"].dt.year
df["Month"] = df["Formatted Date"].dt.month
df["Day"] = df["Formatted Date"].dt.day
df["Hour"] = df["Formatted Date"].dt.hour

print("\nNew Date Features Added Successfully!")
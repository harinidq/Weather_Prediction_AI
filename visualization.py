import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/weatherHistory.csv")

# Convert date column
df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc=True)

# Create new date columns
df["Year"] = df["Formatted Date"].dt.year
df["Month"] = df["Formatted Date"].dt.month
df["Day"] = df["Formatted Date"].dt.day
df["Hour"] = df["Formatted Date"].dt.hour

# -----------------------------
# Temperature Distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Temperature (C)"], bins=30)
plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------
# Humidity Distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Humidity"], bins=30)
plt.title("Humidity Distribution")
plt.xlabel("Humidity")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------
# Temperature vs Humidity
# -----------------------------
plt.figure(figsize=(8,5))
plt.scatter(
    df["Temperature (C)"].sample(5000, random_state=42),
    df["Humidity"].sample(5000, random_state=42),
    alpha=0.5
)
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity")
plt.grid(True)
plt.show()

# -----------------------------
# Monthly Average Temperature
# -----------------------------
monthly_temp = df.groupby("Month")["Temperature (C)"].mean()

plt.figure(figsize=(8,5))
plt.plot(monthly_temp.index, monthly_temp.values, marker='o')
plt.title("Average Monthly Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()
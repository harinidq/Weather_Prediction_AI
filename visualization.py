import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ======================================================
# Create folder to save images
# ======================================================

os.makedirs("static/images", exist_ok=True)

# ======================================================
# Load Dataset
# ======================================================

df = pd.read_csv("dataset/weatherHistory.csv")

print("=" * 50)
print("Dataset Loaded Successfully")
print("=" * 50)

# ======================================================
# Convert Date Column
# ======================================================

df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc=True)

df["Year"] = df["Formatted Date"].dt.year
df["Month"] = df["Formatted Date"].dt.month
df["Day"] = df["Formatted Date"].dt.day
df["Hour"] = df["Formatted Date"].dt.hour

# ======================================================
# 1. Temperature Distribution
# ======================================================

plt.figure(figsize=(8,5))

plt.hist(
    df["Temperature (C)"],
    bins=30,
    edgecolor="black"
)

plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.grid(True)

plt.savefig(
    "static/images/temperature_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 2. Humidity Distribution
# ======================================================

plt.figure(figsize=(8,5))

plt.hist(
    df["Humidity"],
    bins=30,
    edgecolor="black"
)

plt.title("Humidity Distribution")
plt.xlabel("Humidity")
plt.ylabel("Frequency")
plt.grid(True)

plt.savefig(
    "static/images/humidity_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 3. Temperature vs Humidity
# ======================================================

sample = df.sample(5000, random_state=42)

plt.figure(figsize=(8,5))

plt.scatter(
    sample["Temperature (C)"],
    sample["Humidity"],
    alpha=0.5
)

plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity")
plt.grid(True)

plt.savefig(
    "static/images/temp_vs_humidity.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 4. Monthly Average Temperature
# ======================================================

monthly_temp = df.groupby("Month")["Temperature (C)"].mean()

plt.figure(figsize=(8,5))

plt.plot(
    monthly_temp.index,
    monthly_temp.values,
    marker="o",
    linewidth=2
)

plt.title("Average Monthly Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)

plt.savefig(
    "static/images/monthly_temperature.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 5. Correlation Heatmap
# ======================================================

plt.figure(figsize=(12,8))

sns.heatmap(
    df.corr(numeric_only=True),
    cmap="coolwarm",
    annot=False
)

plt.title("Correlation Heatmap")

plt.savefig(
    "static/images/correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 6. Random Forest Feature Importance
# ======================================================

rf = joblib.load("models/random_forest.pkl")

features = [

    "Humidity",
    "Wind Speed (km/h)",
    "Wind Bearing (degrees)",
    "Pressure (millibars)",
    "Visibility (km)",
    "Summary",
    "Precip Type",
    "Month",
    "Day",
    "Hour",
    "Temp_1hr_Ago",
    "Temp_2hr_Ago",
    "Temp_3hr_Ago",
    "Humidity_1hr_Ago",
    "Pressure_1hr_Ago",
    "Wind_1hr_Ago"

]

importance = rf.feature_importances_

importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=True
)

plt.figure(figsize=(10,8))

plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Importance")

plt.savefig(
    "static/images/feature_importance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ======================================================
# 7. Model Comparison
# ======================================================

models = [
    "Linear Regression",
    "Decision Tree",
    "Random Forest",
    "TensorFlow ANN"
]

scores = [
    0.768,
    0.832,
    0.903,
    0.805
]

plt.figure(figsize=(8,5))

plt.bar(models, scores)

plt.ylim(0.70,1.00)

plt.ylabel("R² Score")
plt.title("Model Performance Comparison")

for i, score in enumerate(scores):
    plt.text(
        i,
        score + 0.01,
        str(score),
        ha="center",
        fontsize=10
    )

plt.savefig(
    "static/images/model_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n" + "=" * 50)
print("All Visualizations Created Successfully!")
print("Saved in : static/images/")
print("=" * 50)
import os
import joblib
import numpy as np
import pandas as pd
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from tensorflow.keras.callbacks import EarlyStopping

# -------------------------------------------------
# Create models folder
# -------------------------------------------------

os.makedirs("models", exist_ok=True)

# -------------------------------------------------
# Load Dataset
# -------------------------------------------------

df = pd.read_csv("dataset/weatherHistory.csv")

print("=" * 50)
print("Dataset Loaded")
print("=" * 50)

# -------------------------------------------------
# Remove Missing Values
# -------------------------------------------------

df = df.dropna().reset_index(drop=True)

# -------------------------------------------------
# Date Features
# -------------------------------------------------

df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc=True)

df["Month"] = df["Formatted Date"].dt.month
df["Day"] = df["Formatted Date"].dt.day
df["Hour"] = df["Formatted Date"].dt.hour

# -------------------------------------------------
# Lag Features
# -------------------------------------------------

df["Temp_1hr_Ago"] = df["Temperature (C)"].shift(1)
df["Temp_2hr_Ago"] = df["Temperature (C)"].shift(2)
df["Temp_3hr_Ago"] = df["Temperature (C)"].shift(3)

df["Humidity_1hr_Ago"] = df["Humidity"].shift(1)
df["Pressure_1hr_Ago"] = df["Pressure (millibars)"].shift(1)
df["Wind_1hr_Ago"] = df["Wind Speed (km/h)"].shift(1)

# -------------------------------------------------
# Tomorrow Temperature Target
# -------------------------------------------------

df["Tomorrow_Temperature"] = df["Temperature (C)"].shift(-24)

# Remove NaN rows caused by shifting

df = df.dropna().reset_index(drop=True)

# -------------------------------------------------
# Encode Categories
# -------------------------------------------------

summary_encoder = LabelEncoder()
precip_encoder = LabelEncoder()

df["Summary"] = summary_encoder.fit_transform(df["Summary"])
df["Precip Type"] = precip_encoder.fit_transform(df["Precip Type"])

joblib.dump(summary_encoder, "models/summary_encoder.pkl")
joblib.dump(precip_encoder, "models/precip_encoder.pkl")

# -------------------------------------------------
# Features
# -------------------------------------------------

X = df[[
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
]]

# Target

y = df["Tomorrow_Temperature"]

# -------------------------------------------------
# Train Test Split
# -------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# -------------------------------------------------
# Scaling
# -------------------------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

joblib.dump(scaler, "models/scaler.pkl")

# =====================================================
# MODEL 1 : Linear Regression
# =====================================================

print("\nTraining Linear Regression...")

lr = LinearRegression()

lr.fit(X_train_scaled, y_train)

lr_pred = lr.predict(X_test_scaled)

joblib.dump(lr, "models/linear.pkl")

print("Linear Regression Completed")

# =====================================================
# MODEL 2 : Decision Tree
# =====================================================

print("\nTraining Decision Tree...")

dt = DecisionTreeRegressor(
    max_depth=10,
    random_state=42
)

dt.fit(X_train, y_train)

dt_pred = dt.predict(X_test)

joblib.dump(dt, "models/decision_tree.pkl")

print("Decision Tree Completed")

# =====================================================
# MODEL 3 : Random Forest
# =====================================================

print("\nTraining Random Forest...")

rf = RandomForestRegressor(
    n_estimators=300,
    max_depth=20,
    random_state=42,
    n_jobs=-1
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

joblib.dump(rf, "models/random_forest.pkl")

print("Random Forest Completed")

# =====================================================
# MODEL 4 : TensorFlow ANN
# =====================================================

print("\nTraining TensorFlow ANN...")

ann = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(X_train_scaled.shape[1],)),

    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.2),

    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.2),

    tf.keras.layers.Dense(32, activation="relu"),

    tf.keras.layers.Dense(1)

])

ann.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=10,
    restore_best_weights=True
)

ann.fit(

    X_train_scaled,
    y_train,

    validation_split=0.2,

    epochs=100,

    batch_size=64,

    callbacks=[early_stop],

    verbose=1

)

ann.save("models/ann_model.keras")

ann_pred = ann.predict(X_test_scaled)

print("ANN Completed")

# =====================================================
# MODEL COMPARISON
# =====================================================

print("\n")
print("=" * 60)
print("MODEL COMPARISON")
print("=" * 60)

models = {

    "Linear Regression": lr_pred,
    "Decision Tree": dt_pred,
    "Random Forest": rf_pred,
    "TensorFlow ANN": ann_pred.flatten()

}

best_model = None
best_score = -1

for name, pred in models.items():

    mae = mean_absolute_error(y_test, pred)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    r2 = r2_score(y_test, pred)

    print(f"\n{name}")
    print("MAE :", round(mae, 3))
    print("RMSE:", round(rmse, 3))
    print("R2  :", round(r2, 3))

    if r2 > best_score:
        best_score = r2
        best_model = name

print("\n" + "=" * 60)
print("BEST MODEL :", best_model)
print("BEST R2 SCORE :", round(best_score, 3))
print("=" * 60)

print("\nAll Models Saved Successfully!")
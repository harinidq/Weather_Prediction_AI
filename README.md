# 🌤 Weather Forecasting AI

An AI-powered weather forecasting web application built using Python, Flask, Machine Learning, and the OpenWeather API.

## 🚀 Features

- Predicts tomorrow's temperature
- Fetches live weather data using OpenWeather API
- User only enters the city name
- Flask-based web application
- Trained and compared multiple Machine Learning models

## 🛠 Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- OpenWeather API
- Joblib

## 📊 Model Comparison

| Model | R² Score |
|--------|----------|
| Linear Regression | 0.768 |
| Decision Tree | 0.832 |
| Random Forest | **0.903** |
| TensorFlow ANN | 0.805 |

**Best Model:** Random Forest

## 📂 Project Structure

```
Weather_Prediction_AI/
│
├── app.py
├── train_model.py
├── api_weather.py
├── models/
├── templates/
├── dataset/
├── requirements.txt
└── README.md
```

## ▶️ How to Run

### Clone the repository

```bash
git clone <repository-link>
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

## 🌐 Workflow

1. User enters a city name.
2. Flask receives the request.
3. OpenWeather API fetches live weather data.
4. Weather features are encoded and processed.
5. Random Forest predicts tomorrow's temperature.
6. Prediction is displayed on the webpage.

## 📸 Demo

- Enter city name
- View current weather
- Get tomorrow's predicted temperature

# 📸 Application Screenshots

## Home Page

<img width="1913" height="955" alt="image" src="https://github.com/user-attachments/assets/3e99c408-baf5-4fa6-b03e-a479fd636f85" />


---

## Prediction Result

<img width="1911" height="947" alt="image" src="https://github.com/user-attachments/assets/b605e5f2-6d16-495d-99c9-97f163b4dac0" />


---

# 📊 Data Visualization

## Temperature Distribution

<img width="800" height="500" alt="Figure_1" src="https://github.com/user-attachments/assets/09a2a761-37f7-4199-b354-97168e39fffa" />



---

## Humidity Distribution

<img width="800" height="500" alt="Figure_2" src="https://github.com/user-attachments/assets/8e913beb-5945-44e5-87ff-21a2f10ecb53" />


---

## Temperature vs Humidity

<img width="800" height="500" alt="Figure_3" src="https://github.com/user-attachments/assets/6e1df9d0-e2e7-46f3-a318-f8f58938e226" />


---

## Monthly Average Temperature

<img width="800" height="500" alt="Figure_4" src="https://github.com/user-attachments/assets/38a2d75a-4f3f-4373-ae55-31c607bae14c" />


---

## Correlation Heatmap

<img width="766" height="751" alt="Figure_5" src="https://github.com/user-attachments/assets/a53e35b3-eecc-4d97-ba25-e88a757ada2b" />


---

## Feature Importance

<img width="1000" height="800" alt="Figure_6" src="https://github.com/user-attachments/assets/12c56da4-9e42-4c08-ae2e-65e235c1c345" />


---

## Model Comparison

<img width="800" height="500" alt="Figure_7" src="https://github.com/user-attachments/assets/787d95b0-0ac7-4035-9288-154760ee0f80" />

## 📊 Power BI Analytics Dashboard

An interactive dashboard built on ~95K hourly weather records.

**Data cleaning (Power Query):**
- Removed 1,334 invalid and duplicate records (96,453 → 95,119 rows), including zero-value pressure and humidity readings
- Standardized missing Precip Type values to "Unknown"
- Corrected data types and created Date, Year and Month fields

**Dashboard includes:**
- KPI cards: total records, average humidity, average and max temperature
- Monthly temperature trend, temperature vs humidity scatter plot, weather-type frequency
- Slicers: Month, Year, Precip Type
- DAX measure: Feels Like Gap (apparent minus actual temperature)

**Key insights:** temperature peaks in July–August, and humidity falls as temperature rises.

<img width="970" height="540" alt="Screenshot 2026-12-01 220244" src="https://github.com/user-attachments/assets/70b18a32-844d-43df-880f-bf3bbeaa751e" />



## 👩‍💻 Author

**Harini M D**

- LinkedIn: https://linkedin.com/in/harini-md-745a17263
- GitHub: https://github.com/harinidq

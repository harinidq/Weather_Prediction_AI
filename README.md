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
- TensorFlow (ANN)
- Random Forest
- Decision Tree
- Linear Regression
- Pandas
- NumPy
- OpenWeather API
- HTML & CSS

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

## 👩‍💻 Author

**Harini M D**

- LinkedIn: https://linkedin.com/in/harini-md-745a17263
- GitHub: https://github.com/harinidq
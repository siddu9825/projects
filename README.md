# 🌦 Rainfall Prediction System

A beginner-friendly Machine Learning demo that predicts whether it will **rain or not** based on weather data.  
Built with Python and a **Random Forest Classifier**.

---

## 📁 Project Structure

```
rainfall_prediction/
│
├── rainfall_prediction.py   ← Main script (run this)
├── requirements.txt         ← Python packages needed
└── README.md                ← This file
```

---

## 🧠 How It Works

| Step | What Happens |
|------|-------------|
| 1 | **Generate Dataset** — Creates 500 synthetic weather records |
| 2 | **Preprocess** — Splits into train/test sets, scales features |
| 3 | **Train Model** — Fits a Random Forest with 100 decision trees |
| 4 | **Evaluate** — Tests accuracy, prints classification report |
| 5 | **Feature Importance** — Shows which weather factor matters most |
| 6 | **Predict** — Enter new weather values and get a Rain / No Rain answer |

---

## 📊 Dataset Features

| Feature | Description | Unit |
|---------|-------------|------|
| Temperature | Current air temperature | °C |
| Humidity | Relative humidity | % |
| Pressure | Atmospheric pressure | hPa |
| Wind Speed | Wind speed | km/h |
| **Rain** *(target)* | Will it rain? | 1 = Yes / 0 = No |

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the script
```bash
python rainfall_prediction.py
```

### 3. Try your own values
At the bottom of `rainfall_prediction.py`, edit the `predict_rain()` call:
```python
predict_rain(model, scaler,
             temperature=28.5,   # change this
             humidity=85.0,      # change this
             pressure=980.0,     # change this
             wind_speed=42.0)    # change this
```

---

## 🌲 What is Random Forest?

A **Random Forest** is a collection of many Decision Trees.  
Each tree votes → the majority vote = final prediction.

```
Weather Data
     │
     ├── Tree 1 → Rain
     ├── Tree 2 → Rain
     ├── Tree 3 → No Rain
     ├── ...
     └── Tree 100 → Rain
          ↓
    Majority Vote → 🌧 RAIN
```

This makes it **more accurate and robust** than a single decision tree.

---

## 📈 Expected Output (approximate)

```
STEP 4: Model Evaluation (Test Results)
  ✔ Accuracy : 84.00%

  Classification Report:
               precision  recall  f1-score
  No Rain        0.85      0.83      0.84
  Rain           0.83      0.85      0.84

STEP 5: Feature Importance
  Humidity      : ████████████████  (0.41)
  Pressure      : ████████████      (0.29)
  Wind_Speed    : ████████          (0.19)
  Temperature   : ████              (0.11)
```

---

## 💡 Key Concepts Used

- **Supervised Learning** — model learns from labeled data (Rain: Yes/No)
- **Classification** — output is a category, not a number
- **Train/Test Split** — 80% training, 20% testing
- **StandardScaler** — normalizes features to the same scale
- **Random Forest** — ensemble of decision trees

---

## 🛠 Requirements

- Python 3.8+
- numpy
- pandas
- scikit-learn

---

*Built as a college demo project. Great starting point for learning ML with Python!*

# ============================================================
#   RAINFALL PREDICTION SYSTEM
#   Uses Random Forest Classifier to predict rain (Yes/No)
#   Dataset: Synthetic weather data (temp, humidity, pressure, wind)
# ============================================================

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────
# STEP 1: Generate a Simple Weather Dataset
# ─────────────────────────────────────────
def generate_dataset(n_samples=500, random_state=42):
    """
    Creates a synthetic weather dataset with 500 records.
    Features: Temperature, Humidity, Pressure, Wind Speed
    Target: Rain (1 = Yes, 0 = No)
    """
    print("=" * 55)
    print("  STEP 1: Generating Weather Dataset")
    print("=" * 55)

    np.random.seed(random_state)

    temperature  = np.random.uniform(10, 45, n_samples)   # °C
    humidity     = np.random.uniform(20, 100, n_samples)  # %
    pressure     = np.random.uniform(950, 1050, n_samples) # hPa
    wind_speed   = np.random.uniform(0, 60, n_samples)    # km/h

    # Rain is more likely when: high humidity, low pressure, high wind
    rain_prob = (
        0.5 * (humidity / 100) +
        0.3 * (1 - (pressure - 950) / 100) +
        0.2 * (wind_speed / 60)
    )
    rain = (rain_prob + np.random.normal(0, 0.1, n_samples) > 0.5).astype(int)

    df = pd.DataFrame({
        "Temperature":  temperature.round(1),
        "Humidity":     humidity.round(1),
        "Pressure":     pressure.round(1),
        "Wind_Speed":   wind_speed.round(1),
        "Rain":         rain   # 1 = Yes, 0 = No
    })

    print(f"  ✔ Dataset created: {n_samples} records, 4 features")
    print(f"  ✔ Rain = Yes: {rain.sum()}  |  Rain = No: {n_samples - rain.sum()}")
    print()
    return df


# ─────────────────────────────────────────
# STEP 2: Data Preprocessing
# ─────────────────────────────────────────
def preprocess_data(df):
    """
    Splits data into features/target, then into train/test sets.
    Also scales features so all values are on a similar range.
    """
    print("=" * 55)
    print("  STEP 2: Data Preprocessing")
    print("=" * 55)

    # Separate features (X) and target label (y)
    X = df[["Temperature", "Humidity", "Pressure", "Wind_Speed"]]
    y = df["Rain"]

    # 80% training data, 20% testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Scale features (mean=0, std=1) — helps many ML models
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled  = scaler.transform(X_test)

    print(f"  ✔ Training samples : {len(X_train)}")
    print(f"  ✔ Testing  samples : {len(X_test)}")
    print(f"  ✔ Features scaled  : Temperature, Humidity, Pressure, Wind_Speed")
    print()

    return X_train_scaled, X_test_scaled, y_train, y_test, scaler


# ─────────────────────────────────────────
# STEP 3: Train the Random Forest Model
# ─────────────────────────────────────────
def train_model(X_train, y_train):
    """
    Trains a Random Forest Classifier.
    Random Forest = many decision trees voting together.
    n_estimators=100 means 100 trees are used.
    """
    print("=" * 55)
    print("  STEP 3: Training Random Forest Model")
    print("=" * 55)

    model = RandomForestClassifier(
        n_estimators=100,   # number of trees
        max_depth=5,        # max depth of each tree
        random_state=42     # for reproducibility
    )
    model.fit(X_train, y_train)

    print("  ✔ Model trained successfully!")
    print(f"  ✔ Number of trees  : 100")
    print(f"  ✔ Max tree depth   : 5")
    print()

    return model


# ─────────────────────────────────────────
# STEP 4: Evaluate / Test the Model
# ─────────────────────────────────────────
def evaluate_model(model, X_test, y_test):
    """
    Tests the model on unseen data and prints performance metrics.
    """
    print("=" * 55)
    print("  STEP 4: Model Evaluation (Test Results)")
    print("=" * 55)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    print(f"  ✔ Accuracy : {accuracy * 100:.2f}%\n")

    print("  Classification Report:")
    print("  " + "-" * 45)
    report = classification_report(y_test, y_pred, target_names=["No Rain", "Rain"])
    for line in report.strip().split("\n"):
        print("  " + line)

    print("\n  Confusion Matrix:")
    print("  " + "-" * 25)
    cm = confusion_matrix(y_test, y_pred)
    print(f"  {'':>12} Pred No   Pred Yes")
    print(f"  Actual No  :  {cm[0][0]:>5}     {cm[0][1]:>5}")
    print(f"  Actual Yes :  {cm[1][0]:>5}     {cm[1][1]:>5}")
    print()

    return y_pred


# ─────────────────────────────────────────
# STEP 5: Feature Importance
# ─────────────────────────────────────────
def show_feature_importance(model):
    """
    Shows which weather features matter most for the prediction.
    """
    print("=" * 55)
    print("  STEP 5: Feature Importance")
    print("=" * 55)

    features = ["Temperature", "Humidity", "Pressure", "Wind_Speed"]
    importances = model.feature_importances_

    for feat, imp in sorted(zip(features, importances), key=lambda x: -x[1]):
        bar = "█" * int(imp * 40)
        print(f"  {feat:<14} : {bar} ({imp:.3f})")
    print()


# ─────────────────────────────────────────
# STEP 6: Make a New Prediction
# ─────────────────────────────────────────
def predict_rain(model, scaler, temperature, humidity, pressure, wind_speed):
    """
    Takes new weather values and predicts whether it will rain.

    Parameters:
        temperature  : float  – Temperature in °C
        humidity     : float  – Humidity in %
        pressure     : float  – Atmospheric pressure in hPa
        wind_speed   : float  – Wind speed in km/h
    """
    print("=" * 55)
    print("  STEP 6: Predict for New Weather Data")
    print("=" * 55)

    sample = np.array([[temperature, humidity, pressure, wind_speed]])
    sample_scaled = scaler.transform(sample)

    prediction  = model.predict(sample_scaled)[0]
    probability = model.predict_proba(sample_scaled)[0]

    print(f"  Input Weather:")
    print(f"    Temperature : {temperature} °C")
    print(f"    Humidity    : {humidity} %")
    print(f"    Pressure    : {pressure} hPa")
    print(f"    Wind Speed  : {wind_speed} km/h")
    print()
    print(f"  Prediction  : {'🌧  RAIN expected' if prediction == 1 else '☀️  NO RAIN expected'}")
    print(f"  Confidence  : {max(probability) * 100:.1f}%")
    print(f"  (No Rain: {probability[0]*100:.1f}%  |  Rain: {probability[1]*100:.1f}%)")
    print()


# ─────────────────────────────────────────
# MAIN — Run Everything
# ─────────────────────────────────────────
if __name__ == "__main__":
    print()
    print("╔═══════════════════════════════════════════════════╗")
    print("║        RAINFALL PREDICTION SYSTEM  🌦             ║")
    print("║        Random Forest Classifier Demo              ║")
    print("╚═══════════════════════════════════════════════════╝")
    print()

    # 1. Create dataset
    df = generate_dataset(n_samples=500)

    # 2. Preprocess
    X_train, X_test, y_train, y_test, scaler = preprocess_data(df)

    # 3. Train model
    model = train_model(X_train, y_train)

    # 4. Evaluate
    evaluate_model(model, X_test, y_test)

    # 5. Feature importance
    show_feature_importance(model)

    # 6. Sample prediction — try changing these values!
    predict_rain(model, scaler,
                 temperature=28.5,
                 humidity=85.0,
                 pressure=980.0,
                 wind_speed=42.0)

    predict_rain(model, scaler,
                 temperature=38.0,
                 humidity=30.0,
                 pressure=1020.0,
                 wind_speed=10.0)

    print("=" * 55)
    print("  Demo complete! Edit predict_rain() values to test.")
    print("=" * 55)
    print()

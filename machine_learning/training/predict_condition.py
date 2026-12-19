
import joblib
import pandas as pd

# Load our trained model
model = joblib.load(
    "machine_learning/model/random_forest_model.pkl"
)

# Define new simulated sensor readings
new_readings = pd.DataFrame([
    {
        "temperature_c": 45.0,
        "vibration_rms_g": 0.25,
        "vibration_peak_g": 0.50,
        "frequency_hz": 50.0
    },
    {
        "temperature_c": 68.0,
        "vibration_rms_g": 0.90,
        "vibration_peak_g": 1.80,
        "frequency_hz": 45.0
    },
    {
        "temperature_c": 95.0,
        "vibration_rms_g": 1.80,
        "vibration_peak_g": 3.50,
        "frequency_hz": 40.0
    }
])

# Predict machine conditions
predictions = model.predict(new_readings)

# Display predictions
print("\nMACHINE CONDITION PREDICTIONS")
print("--------------------------------")

for index, prediction in enumerate(predictions):

    print(f"Machine reading {index + 1}")
    print(f"Temperature: {new_readings.iloc[index]['temperature_c']} °C")
    print(f"Vibration: {new_readings.iloc[index]['vibration_rms_g']} g")
    print(f"Predicted condition: {prediction}")
    print("--------------------------------")


import json
import csv
import subprocess
import paho.mqtt.client as mqtt

from pathlib import Path
from datetime import datetime


# --------------------------------------------------
# MQTT CONFIGURATION
# --------------------------------------------------

MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883

MQTT_TOPIC = "edgeai/predictive-maintenance/device01/sensors"


# --------------------------------------------------
# PROJECT FILE CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SENSOR_FILE = PROJECT_ROOT / "simulation" / "esp32_sensor_data.csv"

PREDICTION_FILE = PROJECT_ROOT / "simulation" / "prediction_history.csv"

INFERENCE_PROGRAM = PROJECT_ROOT / "firmware" / "live_inference.exe"


# --------------------------------------------------
# CREATE CSV FILES
# --------------------------------------------------

if not SENSOR_FILE.exists():
    with open(SENSOR_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Temperature",
            "Humidity",
            "Vibration_RMS",
            "Vibration_Peak"
        ])


if not PREDICTION_FILE.exists():
    with open(PREDICTION_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Temperature",
            "Vibration_RMS",
            "Vibration_Peak",
            "Predicted_Condition"
        ])


print(f"Sensor data file: {SENSOR_FILE}")
print(f"Prediction file: {PREDICTION_FILE}")
print(f"C inference program: {INFERENCE_PROGRAM}")


# --------------------------------------------------
# RANDOM FOREST C INFERENCE
# --------------------------------------------------

def run_random_forest(temperature, vibration_rms, vibration_peak):

    if not INFERENCE_PROGRAM.exists():
        print("ERROR: C inference executable not found!")
        return None

    try:

        result = subprocess.run(
            [
                str(INFERENCE_PROGRAM),
                str(temperature),
                str(vibration_rms),
                str(vibration_peak)
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        print("\n========== RANDOM FOREST AI ==========")
        print(result.stdout)

        predicted_condition = None

        for line in result.stdout.splitlines():

            if line.startswith("PREDICTED_CONDITION:"):
                predicted_condition = line.split(":", 1)[1].strip()

        if predicted_condition not in ("NORMAL", "WARNING", "FAULT"):
            print("ERROR: Could not read a valid prediction.")
            return None

        return predicted_condition

    except (subprocess.SubprocessError, OSError) as error:

        print(f"C inference error: {error}")
        return None


# --------------------------------------------------
# MQTT CONNECTION CALLBACK
# --------------------------------------------------

def on_connect(client, userdata, flags, reason_code, properties):

    if reason_code == 0:

        print("\nConnected to MQTT broker!")

        client.subscribe(MQTT_TOPIC)

        print(f"Subscribed to: {MQTT_TOPIC}")

    else:

        print(f"MQTT connection failed: {reason_code}")


# --------------------------------------------------
# RECEIVE, SAVE AND CLASSIFY SENSOR DATA
# --------------------------------------------------

def on_message(client, userdata, message):

    try:

        payload = message.payload.decode("utf-8")
        sensor_data = json.loads(payload)

        temperature = float(sensor_data["temperature_c"])
        humidity = float(sensor_data["humidity_percent"])
        vibration_rms = float(sensor_data["vibration_rms_g"])
        vibration_peak = float(sensor_data["vibration_peak_g"])

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # Save incoming sensor readings
        with open(SENSOR_FILE, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                timestamp,
                temperature,
                humidity,
                vibration_rms,
                vibration_peak
            ])

        print("\n========== ESP32 SENSOR DATA ==========")
        print(f"Temperature: {temperature} °C")
        print(f"Humidity: {humidity} %")
        print(f"Vibration RMS: {vibration_rms} g")
        print(f"Vibration Peak: {vibration_peak} g")
        print("Sensor data saved successfully!")

        # Send readings to the C Random Forest
        prediction = run_random_forest(
            temperature,
            vibration_rms,
            vibration_peak
        )

        # Save prediction only when inference succeeds
        if prediction is not None:

            with open(PREDICTION_FILE, "a", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    timestamp,
                    temperature,
                    vibration_rms,
                    vibration_peak,
                    prediction
                ])

            print(f"AI prediction saved: {prediction}")

        print("=======================================")

    except (ValueError, KeyError, json.JSONDecodeError) as error:

        print(f"Invalid sensor message: {error}")


# --------------------------------------------------
# MQTT CLIENT INITIALISATION
# --------------------------------------------------

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="EdgeAI-Python-Receiver"
)

client.on_connect = on_connect
client.on_message = on_message


# --------------------------------------------------
# START RECEIVER
# --------------------------------------------------

print("\nStarting Edge AI MQTT receiver...")

client.connect(MQTT_BROKER, MQTT_PORT, 60)

client.loop_forever()

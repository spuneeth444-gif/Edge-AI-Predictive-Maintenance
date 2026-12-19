# ⚙️ Edge AI-Based Predictive Maintenance System

**An Edge AI prototype for industrial machine condition monitoring using ESP32 simulation, MQTT communication, Random Forest classification and C-based inference.**

[![Platform](https://img.shields.io/badge/Platform-ESP32-blue)](https://wokwi.com/)
[![Language](https://img.shields.io/badge/Language-C%20%7C%20Python-orange)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-green)](https://scikit-learn.org/)
[![Dashboard](https://img.shields.io/badge/Dashboard-Streamlit-red)](https://streamlit.io/)

---

## 1. Project Overview

The Edge AI-Based Predictive Maintenance System is a software-based embedded systems project designed to demonstrate intelligent machine condition monitoring.

The system simulates an industrial machine using a virtual ESP32 microcontroller and sensor modules in Wokwi. Temperature, humidity and vibration measurements are transmitted through MQTT to a Python-based receiver.

A trained Random Forest classifier, exported from Python into C, processes the sensor measurements and classifies the machine's operating condition into three categories:

- **NORMAL** – Machine operating under normal simulated conditions.
- **WARNING** – Abnormal operating conditions detected.
- **FAULT** – Critical operating condition classified by the model.

The resulting sensor measurements and AI classifications are displayed through a live Streamlit monitoring dashboard.

The project demonstrates an integrated workflow involving sensor simulation, IoT communication, machine learning, C-based inference and real-time visualisation.

## 2. System Architecture

```text
              WOKWI SIMULATION
                    |
               Virtual ESP32
                    |
           --------------------
           |                  |
         DHT22             MPU6050
           |                  |
      Temperature       Accelerometer
       Humidity          Measurements
           |                  |
           ------ ESP32 -------
                    |
              MQTT Protocol
                    |
             HiveMQ Broker
                    |
             Python Receiver
                    |
            Sensor Data CSV
                    |
          C-Based Inference
                    |
            Random Forest Model
                    |
         Machine Condition Output
           /        |        \
        NORMAL   WARNING    FAULT
           \        |        /
             Prediction CSV
                    |
           STREAMLIT DASHBOARD
                    |
           Live Machine Monitoring
```

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Microcontroller | ESP32 |
| Hardware simulation | Wokwi |
| Temperature and humidity sensor | DHT22 |
| Accelerometer | MPU6050 |
| Communication protocol | MQTT |
| MQTT broker | HiveMQ Public Broker |
| Programming languages | C, C++, Python |
| Machine learning | Scikit-learn |
| ML algorithm | Random Forest Classifier |
| Model conversion | m2cgen |
| Edge inference | C |
| Data processing | Pandas |
| Dashboard | Streamlit |
| Data visualisation | Plotly |
| Development environment | Visual Studio Code |
| Version control | Git and GitHub |

## 4. Sensor Data Acquisition

The virtual ESP32 collects measurements from two simulated sensor modules.

**DHT22**
- Temperature (°C)
- Relative humidity (%)

**MPU6050**
- Three-axis accelerometer measurements.
- Vibration RMS (g).
- Vibration Peak (g).

The accelerometer readings are processed to calculate vibration indicators. The sensor measurements are formatted into JSON payloads and transmitted through MQTT.

### Sensor communication

- Wi-Fi: Wokwi-GUEST
- MQTT broker: broker.hivemq.com
- MQTT port: 1883
- MQTT topic: edgeai/predictive-maintenance/device01/sensors

## 5. Machine Learning Model

A Random Forest classifier is trained using a synthetically generated sensor dataset containing 2,400 records.

### Model configuration

| Parameter | Configuration |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of estimators | 100 |
| Maximum tree depth | 8 |
| Training/testing split | 80:20 |
| Random state | 42 |
| Class balancing | Enabled |

### Model input features

The trained model uses three sensor parameters:

1. Temperature
2. Vibration RMS
3. Vibration Peak

### Model performance

The model achieved the following results on the held-out synthetic test dataset:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 87.71% |
| Macro F1-score | 0.88 |
| Weighted F1-score | 0.88 |

### Feature importance

| Sensor Feature | Importance |
|---|---:|
| Temperature | 38.07% |
| Vibration RMS | 36.52% |
| Vibration Peak | 25.41% |

The trained model is saved as a Python `.pkl` file and exported into C source code using m2cgen.

The generated C model is used by the inference executable to classify incoming sensor measurements.

## 6. MQTT Communication and C-Based Inference

The project integrates Python and C to demonstrate a sensor-to-inference workflow.

**Processing sequence:**

1. ESP32 reads simulated sensor measurements.
2. Sensor readings are published to the MQTT broker.
3. Python subscribes to the MQTT topic.
4. Incoming readings are stored in a CSV file.
5. Python invokes the compiled C inference executable.
6. The C program passes the sensor measurements into the exported Random Forest model.
7. The model produces classification scores and selects the highest-scoring class.
8. Python retrieves and stores the predicted machine condition.
9. The Streamlit dashboard displays the latest readings and predictions.

This integration demonstrates the use of a machine learning model exported from Python and executed through a C inference program.

## 7. Monitoring Dashboard

The Streamlit dashboard provides a monitoring interface for visualising incoming sensor measurements and AI classifications.

### Dashboard features

- Machine health status indicator.
- Live temperature monitoring.
- Humidity monitoring.
- Vibration RMS monitoring.
- Vibration Peak monitoring.
- Sensor trend visualisation.
- Machine health trend based on recent AI classifications.
- AI prediction history.
- Sensor event log.
- Automatic dashboard refresh.

The dashboard reads the sensor and prediction CSV files generated by the Python MQTT receiver.

## 8. Repository Structure

```text
Edge-AI-Predictive-Maintenance/
│
├── firmware/
│   ├── include/
│   └── src/
│       ├── alert_system.c
│       ├── random_forest_model.c
│       ├── live_inference.c
│       ├── sensor_simulator.c
│       └── test_model.c
│
├── simulation/
│   └── mqtt_receiver.py
│
├── machine_learning/
│   ├── dataset/
│   │   └── sensor_data.csv
│   │
│   ├── model/
│   │   └── random_forest_model.pkl
│   │
│   └── training/
│       ├── generate_data.py
│       ├── train_model.py
│       ├── export_model.py
│       ├── predict_condition.py
│       └── visualize_data.py
│
├── dashboard/
│   └── app.py
│
├── tests/
├── docs/
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 9. Installation and Execution

### Prerequisites

- Python 3.11
- GCC compiler
- Git
- Visual Studio Code
- Internet connection
- Wokwi account or access to the shared simulation

### Step 1: Clone the repository

```bash
git clone <REPOSITORY_URL>
cd Edge-AI-Predictive-Maintenance
```

### Step 2: Create a virtual environment

For Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Python dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Compile the C inference executable

```powershell
gcc firmware/src/live_inference.c firmware/src/random_forest_model.c -o firmware/live_inference.exe
```

### Step 5: Start the Wokwi simulation

Open the Wokwi project using the link below and start the ESP32 simulation.

### Step 6: Start the MQTT receiver

Open a VS Code terminal and execute:

```powershell
python simulation/mqtt_receiver.py
```

The receiver subscribes to the MQTT topic, collects sensor readings and invokes the C inference executable.

### Step 7: Launch the dashboard

Open another terminal and execute:

```powershell
streamlit run dashboard/app.py
```

Open the local Streamlit URL displayed in the terminal.

**Important:** The Wokwi simulation, MQTT receiver and dashboard must be running for the complete live demonstration.

## 10. Wokwi Simulation

The ESP32 and sensor modules are simulated using Wokwi, an online electronics simulator.

**Project link:**

https://wokwi.com/projects/483834549325859841

The simulation can be opened in a browser without physical ESP32 hardware.

The virtual sensor controls can be used to change temperature, humidity and accelerometer movement during the demonstration.

## 11. Current Implementation and Limitations

The project is a working software-based prototype. Its current limitations include:

- Sensor readings are generated through virtual hardware simulation.
- The machine learning dataset is synthetically generated.
- Model accuracy does not establish real-world industrial fault-detection performance.
- The model classifies current operating conditions rather than predicting future failure times.
- The C inference executable currently runs on a desktop computer, not directly on the ESP32.
- The public MQTT broker is intended for experimentation and demonstration, not production deployment.
- The current vibration measurements are prototype indicators and have not been calibrated against industrial vibration instrumentation.

## 12. Future Scope

Potential extensions include:

- Integration with physical industrial sensors.
- Direct deployment of an optimised inference model on an ESP32.
- FreeRTOS-based multitasking and task scheduling.
- Model validation using real industrial datasets.
- Advanced vibration signal processing and frequency-domain analysis.
- Embedded memory and inference-time benchmarking.
- Secure MQTT communication and device authentication.
- Time-series-based failure prediction.

## 13. Disclaimer

This project is developed for educational, experimental and portfolio demonstration purposes.

The simulated sensor measurements and synthetic machine learning dataset do not establish real-world industrial safety, predictive maintenance reliability or validated fault-detection performance.

---

**Edge AI-Based Predictive Maintenance System**

*Combining embedded systems, IoT communication and machine learning for intelligent machine condition monitoring.*

import pandas as pd
import matplotlib.pyplot as plt

# Load our simulated sensor dataset
data = pd.read_csv(
    "machine_learning/dataset/sensor_data.csv"
)

# Display dataset information
print("\nDATASET INFORMATION")
print(data.info())

print("\nMACHINE CONDITION COUNTS")
print(data["condition"].value_counts())

# Create output folder if it does not exist
import os
os.makedirs("docs", exist_ok=True)

# GRAPH 1: Temperature distribution
plt.figure(figsize=(9, 5))

for condition in ["NORMAL", "WARNING", "FAULT"]:
    subset = data[data["condition"] == condition]

    plt.hist(
        subset["temperature_c"],
        bins=25,
        alpha=0.5,
        label=condition
    )

plt.title("Machine Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Number of Samples")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()
plt.savefig("docs/temperature_distribution.png")
plt.show()


# GRAPH 2: Vibration distribution
plt.figure(figsize=(9, 5))

for condition in ["NORMAL", "WARNING", "FAULT"]:
    subset = data[data["condition"] == condition]

    plt.hist(
        subset["vibration_rms_g"],
        bins=25,
        alpha=0.5,
        label=condition
    )

plt.title("Machine Vibration Distribution")
plt.xlabel("Vibration RMS (g)")
plt.ylabel("Number of Samples")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()
plt.savefig("docs/vibration_distribution.png")
plt.show()


# GRAPH 3: Temperature versus vibration
plt.figure(figsize=(9, 5))

for condition in ["NORMAL", "WARNING", "FAULT"]:
    subset = data[data["condition"] == condition]

    plt.scatter(
        subset["temperature_c"],
        subset["vibration_rms_g"],
        alpha=0.5,
        label=condition
    )

plt.title("Temperature vs Vibration")
plt.xlabel("Temperature (°C)")
plt.ylabel("Vibration RMS (g)")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()
plt.savefig("docs/temperature_vs_vibration.png")
plt.show()

print("\nAll graphs generated successfully!")

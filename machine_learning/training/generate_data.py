
import csv
import random
from pathlib import Path

random.seed(42)

OUTPUT_FILE = Path("machine_learning/dataset/sensor_data.csv")


def generate_sample(condition):

    # Simulate different operating conditions
    if condition == "NORMAL":
        temperature = random.gauss(48, 8)
        vibration_rms = random.gauss(0.35, 0.16)
        frequency = random.gauss(50, 7)

    elif condition == "WARNING":
        temperature = random.gauss(65, 11)
        vibration_rms = random.gauss(0.85, 0.30)
        frequency = random.gauss(47, 9)

    else:
        temperature = random.gauss(82, 13)
        vibration_rms = random.gauss(1.40, 0.45)
        frequency = random.gauss(43, 10)

    # Add small measurement variations
    temperature += random.gauss(0, 1.5)
    vibration_rms += random.gauss(0, 0.04)

    # Keep measurements within physically reasonable
    # simulated limits
    temperature = max(20, min(120, temperature))
    vibration_rms = max(0.02, min(3.0, vibration_rms))
    frequency = max(10, min(70, frequency))

    # Simulate peak vibration
    vibration_peak = (
        vibration_rms * random.uniform(1.4, 2.8)
    )

    # Occasionally introduce sensor spikes
    if random.random() < 0.02:
        vibration_peak *= random.uniform(1.2, 1.8)

    return {
        "temperature_c": round(temperature, 2),
        "vibration_rms_g": round(vibration_rms, 3),
        "vibration_peak_g": round(vibration_peak, 3),
        "frequency_hz": round(frequency, 2),
        "condition": condition
    }


def generate_dataset(samples_per_class=800):

    conditions = ["NORMAL", "WARNING", "FAULT"]
    dataset = []

    for condition in conditions:
        for _ in range(samples_per_class):
            dataset.append(generate_sample(condition))

    random.shuffle(dataset)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=dataset[0].keys()
        )

        writer.writeheader()
        writer.writerows(dataset)

    print("Improved dataset generated successfully!")
    print(f"Total samples: {len(dataset)}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_dataset()

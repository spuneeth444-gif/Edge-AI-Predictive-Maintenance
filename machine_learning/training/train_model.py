import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt
import joblib
from pathlib import Path


# 1. Load the dataset
data = pd.read_csv(
    "machine_learning/dataset/sensor_data.csv"
)

print("Dataset loaded successfully!")
print("Total records:", len(data))


# 2. Separate input features and target
features = [
    "temperature_c",
    "vibration_rms_g",
    "vibration_peak_g"
]

X = data[features]
y = data["condition"]


# 3. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# 4. Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=8,
    random_state=42,
    class_weight="balanced"
)


# 5. Train the model
model.fit(X_train, y_train)

print("\nModel training completed!")


# 6. Make predictions
predictions = model.predict(X_test)


# 7. Evaluate model performance
accuracy = accuracy_score(y_test, predictions)

print("\nMODEL ACCURACY:")
print(f"{accuracy * 100:.2f}%")


print("\nCLASSIFICATION REPORT:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# 8. Generate confusion matrix
matrix = confusion_matrix(
    y_test,
    predictions,
    labels=["NORMAL", "WARNING", "FAULT"]
)

display = ConfusionMatrixDisplay(
    confusion_matrix=matrix,
    display_labels=["NORMAL", "WARNING", "FAULT"]
)

display.plot(cmap="Blues", values_format="d")

plt.title("Machine Condition Classification")
plt.tight_layout()

Path("docs").mkdir(exist_ok=True)

plt.savefig("docs/confusion_matrix.png")
plt.show()


# 9. Save the trained model
Path("machine_learning/model").mkdir(
    parents=True,
    exist_ok=True
)

joblib.dump(
    model,
    "machine_learning/model/random_forest_model.pkl"
)


# 10. Analyse feature importance
importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFEATURE IMPORTANCE:")
print(importance)


# Plot feature importance
plt.figure(figsize=(8, 5))

plt.bar(
    importance["Feature"],
    importance["Importance"]
)

plt.title("Sensor Feature Importance")
plt.xlabel("Sensor Features")
plt.ylabel("Importance Score")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig("docs/feature_importance.png")
plt.show()

print("\nModel saved successfully!")

import joblib
import m2cgen as m2c

from pathlib import Path

# Load our trained Random Forest model
model_path = Path(
    "machine_learning/model/random_forest_model.pkl"
)

model = joblib.load(model_path)

# Convert the trained model into C source code
c_code = m2c.export_to_c(model)

# Create the firmware source directory
output_directory = Path("firmware/src")
output_directory.mkdir(parents=True, exist_ok=True)

# Save generated C source
output_file = output_directory / "random_forest_model.c"

output_file.write_text(c_code, encoding="utf-8")

print("Model converted successfully!")
print("Generated C file:", output_file)
print("C source size:", len(c_code), "characters")

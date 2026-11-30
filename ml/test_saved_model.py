
from pathlib import Path
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MODEL_FILE = ROOT / "ml" / "gradient_boosting_model.joblib"

saved = joblib.load(MODEL_FILE)
model = saved["model"]

# Example project details for a prediction test
sample = pd.DataFrame([{
    "Estimated effort": 5000,
    "Team size": 5,
    "Object points": 100,
    "Development type": "New Development",
    "Application domain": "Business",
    "Programming language used": "Java",
}])

prediction = model.predict(sample)[0]

print("Model loaded successfully!")
print("\nSample input:")
print(sample.to_string(index=False))
print(f"\nPredicted actual effort: {prediction:.2f}")
print("Prediction is non-negative:", prediction >= 0)

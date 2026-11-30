
from pathlib import Path
import pandas as pd
import numpy as np

root = Path(__file__).resolve().parent.parent
file = root / "ml" / "feature_model_predictions.csv"

df = pd.read_csv(file)

# Show actual vs predicted for the best model by MAE
model_column = "Gradient Boosting prediction"

df["Absolute error"] = abs(
    df["Actual effort"] - df[model_column]
)

df["Relative error %"] = (
    df["Absolute error"] / df["Actual effort"] * 100
)

print("FIRST 10 PROJECT PREDICTIONS")
print(
    df[["Actual effort", model_column,
        "Absolute error", "Relative error %"]]
    .head(10)
    .round(2)
    .to_string(index=False)
)

print("\n5 LARGEST PREDICTION ERRORS")
print(
    df.nlargest(5, "Absolute error")[
        ["Actual effort", model_column,
         "Absolute error", "Relative error %"]
    ].round(2).to_string(index=False)
)

print("\nProjects predicted within 25% error:",
      (df["Relative error %"] <= 25).sum(),
      "out of", len(df))

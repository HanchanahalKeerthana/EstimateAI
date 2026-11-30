
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


# --------------------------------------------------
# 1. FILE PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "ml"
    / "data"
    / "raw"
    / "SEERA cost estimation dataset.xlsx"
)

RESULTS_FILE = (
    PROJECT_ROOT
    / "ml"
    / "model_comparison_results.csv"
)


# --------------------------------------------------
# 2. LOAD AND VALIDATE DATASET
# --------------------------------------------------

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found:\n{DATA_FILE}\n"
        "Check the Excel filename and location."
    )

df = pd.read_excel(DATA_FILE, header=1)

required_columns = ["Estimated effort", "Actual effort"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns are missing: {missing_columns}"
    )

# Convert required fields to numeric values
for col in required_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing or invalid effort values
df = df.dropna(subset=required_columns).copy()

# Actual effort must be positive for relative-error metrics
df = df[df["Actual effort"] > 0].copy()

if len(df) < 5:
    raise ValueError(
        "At least 5 valid projects are required for 5-fold "
        "cross-validation."
    )

X = df[["Estimated effort"]]
y = df["Actual effort"]

print("=" * 60)
print("ESTIMATEAI - ML MODEL COMPARISON")
print("=" * 60)
print(f"Dataset: {DATA_FILE.name}")
print(f"Valid project records: {len(df)}")
print("Input feature: Estimated effort")
print("Prediction target: Actual effort")
print("Validation: 5-fold cross-validation")


# --------------------------------------------------
# 3. DEFINE MODELS
# --------------------------------------------------

models = {
    "Linear Regression": make_pipeline(
        SimpleImputer(strategy="median"),
        StandardScaler(),
        LinearRegression()
    ),

    "Random Forest": make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            n_jobs=-1
        )
    ),

    "Gradient Boosting": make_pipeline(
        SimpleImputer(strategy="median"),
        GradientBoostingRegressor(
            n_estimators=100,
            learning_rate=0.05,
            max_depth=2,
            random_state=42
        )
    ),
}


# --------------------------------------------------
# 4. TRAIN AND EVALUATE USING CROSS-VALIDATION
# --------------------------------------------------

cv = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

results = []

for model_name, model in models.items():

    print(f"\nEvaluating: {model_name} ...")

    # Each prediction is made by a model that did not train
    # on that project's fold.
    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=cv,
        n_jobs=1
    )

    # Effort cannot be negative, so clip negative predictions.
    predictions = np.maximum(predictions, 0)

    actual = y.to_numpy()

    absolute_errors = np.abs(actual - predictions)

    relative_errors = absolute_errors / actual

    mae = mean_absolute_error(actual, predictions)

    rmse = np.sqrt(
        mean_squared_error(actual, predictions)
    )

    mmre = np.mean(relative_errors)

    mdmre = np.median(relative_errors)

    pred25 = (
        np.mean(relative_errors <= 0.25) * 100
    )

    results.append({
        "Model": model_name,
        "Projects": len(actual),
        "MAE": round(mae, 3),
        "RMSE": round(rmse, 3),
        "MMRE": round(mmre, 4),
        "MdMRE": round(mdmre, 4),
        "PRED(25)_percent": round(pred25, 2)
    })

    print(f"MAE:      {mae:.3f}")
    print(f"RMSE:     {rmse:.3f}")
    print(f"MMRE:     {mmre:.4f}")
    print(f"MdMRE:    {mdmre:.4f}")
    print(f"PRED(25): {pred25:.2f}%")


# --------------------------------------------------
# 5. DISPLAY AND SAVE RESULTS
# --------------------------------------------------

results_df = pd.DataFrame(results)

# Lower MAE is the primary ranking criterion.
results_df = results_df.sort_values(
    by="MAE",
    ascending=True
).reset_index(drop=True)

RESULTS_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

results_df.to_csv(RESULTS_FILE, index=False)

print("\n" + "=" * 60)
print("FINAL MODEL COMPARISON")
print("=" * 60)

print(results_df.to_string(index=False))

print(f"\nResults saved to:\n{RESULTS_FILE}")

print(
    "\nIMPORTANT: These are baseline results using one input "
    "feature. The best result here is not automatically the "
    "best model for every project or for monetary cost."
)

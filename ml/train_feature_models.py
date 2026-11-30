
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# 1. Locate and load the dataset
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "ml" / "data" / "raw" / "SEERA cost estimation dataset.xlsx"

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

df = pd.read_excel(DATA_FILE, header=1)

# 2. Select information that can be known before a project finishes
numeric_features = [
    "Estimated effort",
    "Team size",
    "Object points",
]

categorical_features = [
    "Development type",
    "Application domain",
    "Programming language used",
]

target = "Actual effort"

required = numeric_features + categorical_features + [target]
missing = [col for col in required if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# 3. Prepare data
for col in numeric_features + [target]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=[target])
df = df[df[target] > 0].copy()

X = df[numeric_features + categorical_features].copy()
y = df[target].copy()

# Handle common unknown-value markers in categorical columns
for col in categorical_features:
    X[col] = X[col].replace(
        ["?", " ?", "", "NA", "N/A"], np.nan
    )

# 4. Process numeric and categorical features separately
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore")),
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features),
])

# 5. Compare models against a simple baseline
models = {
    "Median baseline": DummyRegressor(strategy="median"),
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=200,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    ),
    "Gradient Boosting": GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=2,
        random_state=42,
    ),
}

cv = KFold(n_splits=5, shuffle=True, random_state=42)
results = []

for name, estimator in models.items():
    model = make_pipeline(preprocessor, estimator)

    predictions = cross_val_predict(
        model, X, y, cv=cv, n_jobs=1
    )
    predictions = np.maximum(predictions, 0)

    actual = y.to_numpy()
    relative_errors = np.abs(actual - predictions) / actual

    results.append({
        "Model": name,
        "Projects": len(actual),
        "MAE": mean_absolute_error(actual, predictions),
        "RMSE": np.sqrt(mean_squared_error(actual, predictions)),
        "MMRE": np.mean(relative_errors),
        "MdMRE": np.median(relative_errors),
        "PRED(25)_percent": 100 * np.mean(relative_errors <= 0.25),
    })

# 6. Print and save results
results_df = pd.DataFrame(results).sort_values("MAE")

output_file = ROOT / "ml" / "selected_feature_results.csv"
results_df.to_csv(output_file, index=False)

print("=" * 60)
print("ESTIMATEAI - SELECTED FEATURE EXPERIMENT")
print("=" * 60)
print("Input features:", numeric_features + categorical_features)
print("Target:", target)
print("Valid projects:", len(df))
print("Validation: 5-fold cross-validation")
print("\nLower MAE, RMSE, MMRE and MdMRE are better.")
print("Higher PRED(25) is better.\n")
print(results_df.round(3).to_string(index=False))
print(f"\nResults saved to: {output_file}")


from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import GradientBoostingRegressor


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "ml" / "data" / "raw" / "SEERA cost estimation dataset.xlsx"
MODEL_FILE = ROOT / "ml" / "gradient_boosting_model.joblib"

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

df = pd.read_excel(DATA_FILE, header=1)

for col in numeric_features + ["Actual effort"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["Actual effort"])
df = df[df["Actual effort"] > 0].copy()

X = df[numeric_features + categorical_features].copy()
y = df["Actual effort"].copy()

for col in categorical_features:
    X[col] = X[col].replace(
        ["?", " ?", "", "NA", "N/A"], float("nan")
    )

preprocessor = ColumnTransformer([
    ("numeric", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]), numeric_features),
    ("categorical", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ]), categorical_features),
])

model = make_pipeline(
    preprocessor,
    GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=2,
        random_state=42,
    ),
)

model.fit(X, y)

joblib.dump(
    {
        "model": model,
        "numeric_features": numeric_features,
        "categorical_features": categorical_features,
        "target": "Actual effort",
    },
    MODEL_FILE,
)

print("Model trained and saved successfully!")
print("Training projects:", len(X))
print("Saved model:", MODEL_FILE)
print("Input features:", numeric_features + categorical_features)

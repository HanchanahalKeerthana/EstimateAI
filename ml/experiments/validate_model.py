
from pathlib import Path
import numpy as np
import pandas as pd

from sklearn.dummy import DummyRegressor
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error


ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "ml" / "data" / "raw" / "SEERA cost estimation dataset.xlsx"

df = pd.read_excel(FILE, header=1)

numeric = ["Estimated effort", "Team size", "Object points"]
categorical = [
    "Development type",
    "Application domain",
    "Programming language used",
]

for col in numeric + ["Actual effort"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["Actual effort"])
df = df[df["Actual effort"] > 0].copy()

X = df[numeric + categorical].copy()
y = df["Actual effort"]

for col in categorical:
    X[col] = X[col].replace(["?", " ?", "", "NA", "N/A"], np.nan)

preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ]), numeric),
    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encode", OneHotEncoder(handle_unknown="ignore")),
    ]), categorical),
])

models = {
    "Median baseline": DummyRegressor(strategy="median"),
    "Gradient Boosting": GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.05,
        max_depth=2,
        random_state=42,
    ),
}

cv = KFold(n_splits=5, shuffle=True, random_state=42)

for name, estimator in models.items():
    if name == "Median baseline":
        model = estimator
    else:
        model = make_pipeline(preprocessor, estimator)

    pred = cross_val_predict(model, X, y, cv=cv)
    pred = np.maximum(pred, 0)

    actual = y.to_numpy()
    mae = mean_absolute_error(actual, pred)
    rmse = np.sqrt(mean_squared_error(actual, pred))

    print(f"\n{name}")
    print(f"MAE:  {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")

print("\nLower MAE and RMSE are better.")

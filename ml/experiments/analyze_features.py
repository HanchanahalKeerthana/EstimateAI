
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent.parent
file = root / "ml" / "data" / "raw" / "SEERA cost estimation dataset.xlsx"

df = pd.read_excel(file, header=1)

columns = [
    "Estimated effort",
    "Estimated  duration",
    "Object points",
    "Estimated size",
    "Team size",
    "Daily working hours",
    "Actual effort",
]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("FEATURE CORRELATION WITH ACTUAL EFFORT")
print("(Closer to +1 or -1 means a stronger linear relationship)\n")

correlations = df[columns].corr(numeric_only=True)["Actual effort"]
print(correlations.drop("Actual effort").sort_values(
    key=abs, ascending=False
).round(3).to_string())

print("\nMISSING VALUES")
print(df[columns].isna().sum().to_string())

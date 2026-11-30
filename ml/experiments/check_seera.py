
import pandas as pd

file = "ml/data/raw/SEERA cost estimation dataset.xlsx"
df = pd.read_excel(file, header=1)

# Select the actual column names from the dataset
columns = [
    "Estimated effort",
    "Actual effort",
    "Estimated  duration",
    "Actual duration",
]

print("Selected columns:")
print(df[columns].head())

print("\nDataset shape:", df[columns].shape)

print("\nData types:")
print(df[columns].dtypes)

print("\nActual effort statistics:")
print(df["Actual effort"].describe())

print("\nZero or negative actual effort:",
      (df["Actual effort"] <= 0).sum())


import pandas as pd

df = pd.read_csv("ml/data/raw/desharnais.csv")

print("Dataset loaded successfully!")
print("Number of project records:", len(df))
print("Number of columns:", len(df.columns))
print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())


print("\nMissing-value check:")
print(df.isnull().sum())

print("\nValues marked as -1:")
print((df == -1).sum())

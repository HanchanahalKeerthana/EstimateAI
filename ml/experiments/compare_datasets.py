
import pandas as pd

files = {
    "Desharnais": "ml/data/raw/desharnais.csv",
    "SEERA Cost Estimation": "ml/data/raw/SEERA cost estimation dataset.xlsx",
    "SEERA Original Raw Data": "ml/data/raw/SEERA dataset original raw data.xlsx",
}

for name, path in files.items():
    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    try:
        if path.endswith(".csv"):
            df = pd.read_csv(path)
        else:
            df = pd.read_excel(path, header=1)

        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("\nColumn names:")
        for column in df.columns:
            print("-", repr(column))

        print("\nFirst 2 rows:")
        print(df.head(2).to_string(index=False))

    except Exception as error:
        print("Could not read this file:", error)

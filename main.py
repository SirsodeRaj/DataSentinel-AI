
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

file_path = (
    BASE_DIR / "data" / "raw" / "current_data.csv"
)

df = pd.read_csv(file_path)

print("=" * 50)
print("DATASENTINEL AI")
print("Initial Dataset Analysis")
print("=" * 50)

print("\nDataset Shape:")
print(df.shape)

print("\nFirst Five Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nDataset analysis completed.")
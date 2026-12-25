from pathlib import Path
import pandas as pd

# Find the project folder
project_folder = Path(__file__).resolve().parent

# Load the cleaned dataset
input_file = project_folder / "dataset" / "Online Retail.xlsx"

df = pd.read_excel(input_file)

# Display basic information
print("Dataset Overview")
print("----------------")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
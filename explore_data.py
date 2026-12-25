import pandas as pd
from pathlib import Path

# Locate the dataset

file_path = Path("dataset") / "Online Retail.xlsx"

# Check whether the file exists

if not file_path.exists():
  print("Dataset not found!")
  print("Please check the file name and dataset folder.")

else:
# Load the dataset
  df = pd.read_excel(file_path)


# Display the first five rows
print("\n--- FIRST FIVE ROWS ---")
print(df.head())

# Display the number of rows and columns
print("\n--- DATASET SHAPE ---")
print(df.shape)

# Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Display data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Generate summary statistics
print("\n--- SUMMARY STATISTICS ---")
print(df.describe(include="all"))


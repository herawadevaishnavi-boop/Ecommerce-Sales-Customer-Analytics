from pathlib import Path
import pandas as pd

# Find the project folder
project_folder = Path(__file__).resolve().parent

# Load the dataset
input_file = project_folder / "dataset" / "Online Retail.xlsx"

df = pd.read_excel(input_file)

print("Original dataset shape:", df.shape)

# Step 1: Remove duplicate records
df = df.drop_duplicates()

# Step 2: Remove rows with missing customer IDs
df = df.dropna(subset=["CustomerID"])

# Step 3: Remove invalid quantities
df = df[df["Quantity"] > 0]

# Step 4: Remove invalid prices
df = df[df["UnitPrice"] > 0]

# Step 5: Calculate total sales
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

# Step 6: Save the cleaned dataset
output_folder = project_folder / "output"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "cleaned_sales.csv"
df.to_csv(output_file, index=False)

# Display results
print("\nData cleaning completed!")
print("Cleaned dataset shape:", df.shape)
print("Total sales:", round(df["TotalSales"].sum(), 2))
print("Saved file:", output_file)

print("\nFirst five cleaned records:")
print(df.head())
from pathlib import Path
import pandas as pd

# Find the project folder
project_folder = Path(__file__).resolve().parent

# Load the cleaned dataset
input_file = project_folder / "output" / "cleaned_sales.csv"

df = pd.read_csv(input_file)

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create a YearMonth column
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

# 1. Total Revenue
total_revenue = df["TotalSales"].sum()

print("\n========== SALES ANALYSIS ==========")
print(f"\nTotal Revenue: £{total_revenue:,.2f}")

# 2. Top 10 Best-Selling Products by Quantity
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS ==========")
print(top_products)

# 3. Monthly Revenue
monthly_revenue = (
    df.groupby("YearMonth")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 MONTHS BY REVENUE ==========")
print(monthly_revenue.head(10))

# 4. Top 10 Customers by Revenue
top_customers = (
    df.groupby("CustomerID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 CUSTOMERS ==========")
print(top_customers)

# 5. Save the analysis results
output_folder = project_folder / "output"

top_products.to_csv(output_folder / "top_products.csv")
monthly_revenue.to_csv(output_folder / "monthly_revenue.csv")
top_customers.to_csv(output_folder / "top_customers.csv")

print("\nAnalysis completed successfully!")
print("Results saved in the output folder.")
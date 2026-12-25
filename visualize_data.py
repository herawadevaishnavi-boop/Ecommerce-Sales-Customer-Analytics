from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Find the project folder
project_folder = Path(__file__).resolve().parent

# Load the cleaned dataset
input_file = project_folder / "output" / "cleaned_sales.csv"
df = pd.read_csv(input_file)

# Convert InvoiceDate into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create the output folder for charts
chart_folder = project_folder / "visualizations"
chart_folder.mkdir(exist_ok=True)

# -----------------------------------
# 1. Monthly Revenue Trend
# -----------------------------------

df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_revenue = (
    df.groupby("YearMonth")["TotalSales"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(12, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(chart_folder / "monthly_revenue.png")
plt.close()

# -----------------------------------
# 2. Top 10 Products
# -----------------------------------

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products by Quantity Sold")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(chart_folder / "top_10_products.png")
plt.close()

# -----------------------------------
# 3. Top 10 Customers
# -----------------------------------

top_customers = (
    df.groupby("CustomerID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
plt.barh(
    top_customers.index.astype(str),
    top_customers.values
)
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig(chart_folder / "top_10_customers.png")
plt.close()

print("Visualizations created successfully!")
print("Charts saved in:", chart_folder)
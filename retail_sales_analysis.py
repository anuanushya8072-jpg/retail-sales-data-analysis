"""
Retail Sales Data Analysis
Dataset: retail_sales_dataset.csv (synthetic sample data for learning)
Run: python retail_sales_analysis.py
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("retail_sales_dataset.csv", parse_dates=["Order_Date"])

# Basic inspection
print(df.head())
print("\nDataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# Summary metrics
total_sales = df["Sales_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_sales / total_orders

print("\nTotal sales (INR):", round(total_sales, 2))
print("Total orders:", total_orders)
print("Units sold:", total_units)
print("Average sales per order (INR):", round(average_order_value, 2))

# Grouped analysis
product_sales = df.groupby("Product")["Sales_INR"].sum().sort_values(ascending=False)
city_sales = df.groupby("City")["Sales_INR"].sum().sort_values(ascending=False)
category_sales = df.groupby("Category")["Sales_INR"].sum().sort_values(ascending=False)
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Sales_INR"].sum()

print("\nSales by product:\n", product_sales)
print("\nSales by city:\n", city_sales)
print("\nSales by category:\n", category_sales)
print("\nMonthly sales:\n", monthly_sales)

# Visualizations
product_sales.sort_values().plot(kind="barh", title="Sales by Product", xlabel="Sales (INR)")
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()

city_sales.plot(kind="bar", title="Sales by City", ylabel="Sales (INR)")
plt.tight_layout()
plt.savefig("sales_by_city.png")
plt.show()

category_sales.plot(kind="pie", autopct="%1.1f%%", title="Sales Share by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend", ylabel="Sales (INR)")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

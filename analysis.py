print("Hello World!")
import pandas as pd

# Read CSV file
df = pd.read_csv("sales_data.csv")

print("===== SALES DATA ANALYTICS DASHBOARD =====\n")

# First 5 rows
print("First 5 Records:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Total Sales
df["Sales"] = df["Quantity"] * df["Price"]

print("\nTotal Sales =", df["Sales"].sum())

# Total Profit
print("Total Profit =", df["Profit"].sum())

# Top Selling Product
top_product = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\nTop Selling Products:")
print(top_product)
import matplotlib.pyplot as plt

# Top selling products
top_products = df.groupby("Product")["Quantity"].sum()

plt.figure(figsize=(8,5))
top_products.plot(kind="bar")

plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")

plt.tight_layout()
#plt.show()

plt.savefig("sales_chart.png")
print("\n===== Missing Values =====")
print(df.isnull().sum())
print("\n===== Duplicate Rows =====")
print(df.duplicated().sum())
print("\n===== Data Types =====")
print(df.dtypes)
print("\n===== Revenue Analysis =====")

total_revenue = df["Sales"].sum()
print("Total Revenue:", total_revenue)

average_revenue = df["Sales"].mean()
print("Average Revenue:", average_revenue)

highest_sale = df["Sales"].max()
print("Highest Sale:", highest_sale)

lowest_sale = df["Sales"].min()
print("Lowest Sale:", lowest_sale)
print("\n===== Top Revenue Products =====")

top_revenue = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print(top_revenue)
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
top_revenue.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("revenue_chart.png")
plt.show()
# Monthly Sales Trend

df['Date'] = pd.to_datetime(df['Date'])
df["Revenue"] = df["Quantity"] * df["Price"]

monthly_sales = df.groupby(df['Date'].dt.month)['Revenue'].sum()

print("\n===== Monthly Sales =====")
print(monthly_sales)

plt.figure(figsize=(8,5))
monthly_sales.plot(kind='line', marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid()
plt.savefig("monthly_sales_trend.png")

plt.show()
import matplotlib.pyplot as plt

# Top revenue products
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top_products.plot(kind='bar')
plt.title("Top Revenue Products")
plt.xlabel("Products")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("top_revenue_products.png")
plt.show()

import matplotlib.pyplot as plt

# Bar Chart - Top 5 Products
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(8,5))
top_products.plot(kind="bar")
plt.title("Top 5 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Line Chart - Sales by Category

category_sales = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar", marker="o", color="orange")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
# Pie Chart - Sales Distribution by Category

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,6))
plt.pie(category_sales, labels=category_sales.index, autopct="%1.1f%%", startangle=90)
plt.title("Sales Distribution by Category")
plt.axis("equal")
plt.savefig("pie_chart.png")
plt.show() #plt.show                          


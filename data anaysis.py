# Make sure required libraries are installed before running the script
# You can install them by running in terminal:
# pip install pandas matplotlib

import sys

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError as e:
    print("Missing library:", e)
    print("\nPlease install it using: pip install pandas matplotlib")
    sys.exit(1)

# 1. Load the data
# Replace 'sales_data.csv' with your file path
df = pd.read_csv("sales_data.csv")

# Preview data
print("First 5 rows:")
print(df.head())
print("\nSummary:")
print(df.describe())
print("\nInfo:")
print(df.info())

# 2. Basic Analysis
# Total sales
print("\nTotal Sales:", df['Sales'].sum())

# Sales by product
sales_by_product = df.groupby('Product')['Sales'].sum().reset_index()
print("\nSales by Product:\n", sales_by_product)

# Sales by region
sales_by_region = df.groupby('Region')['Sales'].sum().reset_index()
print("\nSales by Region:\n", sales_by_region)

# Monthly sales trend
# Ensure Date column is datetime
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()

# 3. Charts
plt.figure(figsize=(10,6))
plt.bar(sales_by_product['Product'], sales_by_product['Sales'])
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(10,6))
plt.bar(sales_by_region['Region'], sales_by_region['Sales'], color='orange')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

plt.figure(figsize=(10,6))
plt.plot(monthly_sales['Month'].astype(str), monthly_sales['Sales'], marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()

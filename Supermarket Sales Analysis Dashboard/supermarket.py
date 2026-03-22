# Supermarket Sales Analysis

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("supermarket_sales.csv")

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Monthly revenue
monthly_sales = df.groupby(df['Date'].dt.month)['Total'].sum()

print(monthly_sales)

# Best selling products
product_sales = df.groupby('ProductLine')['Total'].sum()
print(product_sales.sort_values(ascending=False))

# Branch performance
branch_sales = df.groupby('Branch')['Total'].sum()
print(branch_sales)

# Plot revenue trend
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()
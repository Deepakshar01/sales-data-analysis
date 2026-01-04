# sales_analysis.py
# Week 3 - Sales Data Analysis Project
# Author: Deepak Sharma

import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("sales_data.csv")

print("=== First 5 Rows ===")
print(df.head())

# Step 2: Basic information
print("\n=== Dataset Info ===")
print(df.info())

print("\nRows & Columns:", df.shape)

# Step 3: Handle missing values
df['Quantity'] = df['Quantity'].fillna(0)
df['Total_Sales'] = df['Total_Sales'].fillna(df['Quantity'] * df['Price'])


# Step 4: Remove duplicates (if any)
df.drop_duplicates(inplace=True)

# Step 5: Analysis
total_revenue = df['Total_Sales'].sum()
average_sale = df['Total_Sales'].mean()
max_sale = df['Total_Sales'].max()

# Best selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Step 6: Display results
print("\n=== Analysis Results ===")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Average Sale Value: ₹{average_sale:,.2f}")
print(f"Highest Single Sale: ₹{max_sale:,.2f}")
print(f"Best Selling Product: {best_product}")

# Step 7: Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned data saved as cleaned_sales_data.csv")

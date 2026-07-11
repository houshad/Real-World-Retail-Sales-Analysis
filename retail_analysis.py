import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

print("="*60)
print("FIRST 5 ROWS")
print("="*60)
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

# Data Information
print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)


# Convert Date Columns
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Statistical Summary
print("\nStatistical Summary")
print(df.describe())

# Total Sales & Profit
print("\nTotal Sales : ${:,.2f}".format(df['Sales'].sum()))
print("Total Profit: ${:,.2f}".format(df['Profit'].sum()))

# Category Wise Sales
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)

print("\nCategory Sales")
print(category_sales)

# Sub Category Sales
sub_sales = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False)

print("\nTop Sub Categories")
print(sub_sales.head(10))

# Region Profit
region_profit = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)

print("\nProfit by Region")
print(region_profit)

# Segment Sales
segment_sales = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)

print("\nSales by Segment")
print(segment_sales)

# Top Products
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products")
print(top_products)

# Monthly Sales
df['Month'] = df['Order Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMonthly Sales")
print(monthly_sales)

# VISUALIZATIONS
sns.set(style="whitegrid")

# 1 Monthly Sales Trend
plt.figure(figsize=(12,6))
monthly_sales.plot(color='blue')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# 2 Category Sales
plt.figure(figsize=(8,5))
sns.barplot(x=category_sales.index,
            y=category_sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# 3 Profit by Region
plt.figure(figsize=(8,5))
sns.barplot(x=region_profit.index,
            y=region_profit.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# 4 Segment Sales
plt.figure(figsize=(8,5))
plt.pie(segment_sales,
        labels=segment_sales.index,
        autopct="%1.1f%%",
        startangle=90)
plt.title("Sales Distribution by Segment")
plt.show()

# 5 Top Products
plt.figure(figsize=(12,6))
sns.barplot(
    x=top_products.values,
    y=top_products.index
)
plt.title("Top 10 Selling Products")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

# 6 Sales Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Sales'], bins=30, kde=True)
plt.title("Distribution of Sales")
plt.tight_layout()
plt.show()

# 7 Correlation Heatmap
plt.figure(figsize=(7,5))
corr = df[['Sales','Quantity','Discount','Profit']].corr()

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# BUSINESS INSIGHTS
print("\n" + "="*60)
print("BUSINESS INSIGHTS")
print("="*60)

print("\n1. Highest Sales Category:")
print(category_sales.idxmax())

print("\n2. Highest Profit Region:")
print(region_profit.idxmax())

print("\n3. Best Customer Segment:")
print(segment_sales.idxmax())

print("\n4. Best Selling Product:")
print(top_products.idxmax())

best_month = monthly_sales.idxmax()

print("\n5. Highest Sales Month:")
print(best_month)

print("\nAverage Discount:")
print(round(df['Discount'].mean(),2))

print("\nAverage Profit:")
print(round(df['Profit'].mean(),2))

# CONCLUSION
print("\n" + "="*60)
print("FINAL CONCLUSION")
print("="*60)

print("""
The retail sales dataset was successfully analyzed.

Key Findings:

• Technology, Furniture, and Office Supplies contribute significantly to sales.

• The West region generated the highest profit.

• Consumer customers generated the highest revenue.

• A few products contribute disproportionately to overall sales.

• Sales show monthly fluctuations, indicating seasonal demand.

• Higher discounts generally reduce profit.

This analysis helps businesses understand customer purchasing
behavior, identify profitable regions and categories, optimize
inventory, and improve strategic decision-making.
""")
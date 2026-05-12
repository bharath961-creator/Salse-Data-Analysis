import pandas as pd
import seaborn as sns
# Load dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding='latin1')

# Show first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Show dataset shape
print("\nROWS AND COLUMNS:")
print(df.shape)

# Show column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())
# Total Sales
total_sales = df['Sales'].sum()
print("\nTOTAL SALES:")
print(total_sales)

# Total Profit
total_profit = df['Profit'].sum()
print("\nTOTAL PROFIT:")
print(total_profit)

# Average Sales
average_sales = df['Sales'].mean()
print("\nAVERAGE SALES:")
print(average_sales)
# Region-wise sales
region_sales = df.groupby('Region')['Sales'].sum()

print("\nREGION WISE SALES:")
print(region_sales)
import matplotlib.pyplot as plt

# Bar chart
plt.figure(figsize=(8,5))

region_sales.plot(kind='bar')

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()
# Top 10 products by sales
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

print("\nTOP 10 PRODUCTS:")
print(top_products)
# Top products chart
plt.figure(figsize=(10,6))

top_products.plot(kind='barh')

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Products")

plt.show()
# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Extract month
df['Month'] = df['Order Date'].dt.month

# Monthly sales
monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMONTHLY SALES:")
print(monthly_sales)
# Monthly sales trend chart
plt.figure(figsize=(10,5))

monthly_sales.plot(marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.show()
# Profit vs Sales scatter plot
plt.figure(figsize=(8,5))

sns.scatterplot(x='Sales', y='Profit', data=df)

plt.title("Profit vs Sales")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.show()
# Category-wise sales
category_sales = df.groupby('Category')['Sales'].sum()

print("\nCATEGORY SALES:")
print(category_sales)
# Pie chart
plt.figure(figsize=(7,7))

category_sales.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Sales by Category")
plt.ylabel("")

plt.show()
# Save cleaned dataset
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")
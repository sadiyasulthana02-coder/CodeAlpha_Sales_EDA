import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_csv("Superstore sales dataset.csv")

# 2. Basic Information
print("First 5 Rows:")
print(df.head())
print("\nShape of Dataset:")
print(df.shape)

# 3. Data Cleaning - Check Missing and Duplicate Values
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

# 4. Total Sales
print("\nTotal Sales:", df['Sales'].sum())

# 5. Sales by Region
print("\nSales by Region:")
print(df.groupby('Region')['Sales'].sum())

# 6. Profit by Category
print("\nProfit by Category:")
print(df.groupby('Category')['Profit'].sum())

# 7. Graph 1 - Region wise Sales
plt.figure()
df.groupby('Region')['Sales'].sum().plot(kind='bar', color='skyblue')
plt.title("Region wise Sales")
plt.ylabel("Sales")
plt.savefig("region_sales.png")
plt.close()

# 8. Graph 2 - Category wise Profit
plt.figure()
df.groupby('Category')['Profit'].sum().plot(kind='bar', color='orange')
plt.title("Category wise Profit")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("category_profit.png")
plt.close()

print("\nBoth graphs saved successfully!")
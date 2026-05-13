import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"D:\darani\superstore sales\train.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# =========================
# DATASET INFORMATION
# =========================

print("FIRST 5 ROWS")
print(df.head())

print("\n---------------------------")

print("COLUMN NAMES")
print(df.columns)

print("\n---------------------------")

print("DATASET INFO")
print(df.info())

print("\n---------------------------")

# =========================
# KPI ANALYSIS
# =========================

# Total Sales
total_sales = df["Sales"].sum()

# Total Orders
total_orders = df["Order ID"].nunique()

# Average Sales
average_sales = df["Sales"].mean()

print("KPI ANALYSIS")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Average Sales:", average_sales)

print("\n---------------------------")

# =========================
# MONTHLY SALES TREND
# =========================

monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print("MONTHLY SALES TREND")
print(monthly_sales)

print("\n---------------------------")

# =========================
# TOP SELLING PRODUCTS
# =========================

top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False)

print("TOP 10 SELLING PRODUCTS")
print(top_products.head(10))

print("\n---------------------------")

# =========================
# REGION-WISE SALES
# =========================

region_sales = df.groupby("Region")["Sales"].sum()

print("REGION-WISE SALES")
print(region_sales)

print("\n---------------------------")

# =========================
# CATEGORY-WISE SALES
# =========================

category_sales = df.groupby("Category")["Sales"].sum()

print("CATEGORY-WISE SALES")
print(category_sales)

print("\n---------------------------")

# =========================
# CUSTOMER SEGMENT ANALYSIS
# =========================

segment_sales = df.groupby("Segment")["Sales"].sum()

print("CUSTOMER SEGMENT ANALYSIS")
print(segment_sales)

print("\n---------------------------")

# =========================
# CHARTS
# =========================

# Monthly Sales Trend
monthly_sales.plot(kind='line')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

# Region-wise Sales
region_sales.plot(kind='bar')

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()

# Category-wise Sales
category_sales.plot(kind='bar')

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()

# Customer Segment Analysis
segment_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Customer Segment Analysis")

plt.show()

print("ANALYSIS COMPLETED SUCCESSFULLY")
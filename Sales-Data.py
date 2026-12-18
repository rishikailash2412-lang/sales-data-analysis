import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Date": [
        "2026-01-05", "2026-01-10", "2026-01-15",
        "2026-01-20", "2026-02-05", "2026-02-12",
        "2026-02-18", "2026-02-25", "2026-03-03",
        "2026-03-10", "2026-03-15", "2026-03-20",
        "2026-03-25", "2026-04-02", "2026-04-10"
    ],
    "Product": [
        "Laptop", "Mobile", "Headphones",
        "Keyboard", "Laptop", "Mobile",
        "Headphones", "Laptop", "Mobile",
        "Keyboard", "Laptop", "Headphones",
        "Mobile", "Laptop", "Keyboard"
    ],
    "City": [
        "Chennai", "Bangalore", "Chennai",
        "Mumbai", "Mumbai", "Bangalore",
        "Chennai", "Delhi", "Mumbai",
        "Chennai", "Bangalore", "Delhi",
        "Mumbai", "Chennai", "Bangalore"
    ],
    "Quantity": [
        2, 3, 5, 4, 1, 4, 3, 2, 5,
        6, 3, 4, 2, 1, 5
    ],
    "Price": [
        45000, 15000, 2000, 1000, 45000,
        15000, 2000, 45000, 15000, 1000,
        45000, 2000, 15000, 45000, 1000
    ]
}

df = pd.DataFrame(data)
df.to_csv("sales_data.csv", index=False)

df = pd.read_csv("sales_data.csv")

print(df.head())
print(df.info())
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df["Product"] = df["Product"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Price"] = df["Price"].fillna(df["Price"].median())

df["Date"] = pd.to_datetime(df["Date"])

df["Sales"] = df["Quantity"] * df["Price"]

total_sales = df["Sales"].sum()

df["Month"] = df["Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()
best_month = monthly_sales.idxmax()

product_sales = df.groupby("Product")["Sales"].sum()
product_sales = product_sales.sort_values(ascending=False)
top_product = product_sales.idxmax()

city_sales = df.groupby("City")["Sales"].sum()
city_sales = city_sales.sort_values(ascending=False)
best_city = city_sales.idxmax()

print("\nTotal Sales Revenue:", total_sales)
print("\nMonthly Sales:")
print(monthly_sales)
print("Highest Sales Month:", best_month)

print("\nProduct Sales:")
print(product_sales)
print("Top Selling Product:", top_product)

print("\nCity-wise Sales:")
print(city_sales)
print("Best Performing City:", best_city)

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")
plt.title("Product Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Sales Revenue")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

plt.figure(figsize=(8, 5))
city_sales.plot(kind="bar")
plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Sales Revenue")
plt.tight_layout()
plt.savefig("city_sales.png")
plt.show()

print("\n===== FINAL SALES REPORT =====")
print("Total Revenue:", total_sales)
print("Best Month:", best_month)
print("Top Product:", top_product)
print("Best City:", best_city)
print("Sales Analysis Completed Successfully!")

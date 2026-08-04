import pandas as pd

# Read Excel
data = pd.read_excel("sales.xlsx")

# Show original data
print("Original Data")
print(data)

# Remove duplicates
data = data.drop_duplicates()

# Remove missing values
data = data.dropna()

# Create New Total Sales column
data["TotalSales"] = data["Price"] * data["Quantity"]

print("Total Revenue")
print(data["TotalSales"].sum())

print("Total Quantity Sold")
print(data["Quantity"].sum())

print("Unique Customers")
print(data["CustomerNo"].nunique())

print("Unique Products")
print(data["ProductNo"].nunique())

print("Countries")
print(data["Country"].nunique())

country_sales = data.groupby("Country")["TotalSales"].sum()

print(country_sales.sort_values(ascending=False).head(10))

print(data["Date"].head(10))
print(data["Date"].dtype)

# Save cleaned data
data.to_excel("clean_sales.xlsx", index=False)

print("Data cleaned successfully!")



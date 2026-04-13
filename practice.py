# Import Libraries
import pandas as pd # pandas - handles tables 
import matplotlib.pyplot as plt # matplotlib - used to create graphs
import numpy as np # numpy - used for maths (regression line)

# File Name
file_name = "daily_rza_data_small.csv" # stores the file name so we can load it

# Load Data
data = pd.read_csv(file_name) # reads CSV file and converts it into a table (dataframe)

# Inspect Data
print("Data Loaded")
print("Shape (rows, columns): ", data.shape) # shows number of rows and columns

print("\nColumn Headings:")
print(list(data.columns)) # shows a list of column names

print("\nFirst 5 rows:")
print(data.head()) # shows first 5 rows 

# Convert Date
data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
# converts text dates into real date format
# errors="coerce" = if in invalid date

print("After Date Conversion")
print(data[["Date", "Visitors"]].head())

# Clean Data
print("\n Rows Where Visiors is equal to 0 is removed")
print(data[data["Visitors"] == 0])

data = data[data["Visitors"] != 0] # keeps only rows where visitors is NOT 0

print("After Removing Visitors")
print("New shape (rows, columns):", data.shape)

# Create A New Column

data["TotalRevenue"] = (data["TicketSales"] + data["GiftShopSales"] + data["CafeSales"] - data["Refunds"])
# creates a new column combining revenue streams

print("\nData With Total Revenue (First 5 rows)")
print(data[["Date", "Visitors", "TotalRevenue"]].head())

# Summary Statistics 

total_revenue = data["TotalRevenue"].sum() # adds all revenue values
average_revenue = data["TotalRevenue"].mean() # calculates average revenue per day

print("Summary")
print("Total revenue for all days:", round(total_revenue, 2))
print("Average daily revenue:", round(total_revenue, 2))

# Find Best Day 

best_index = data["TotalRevenue"].idxmax()
print(best_index)

best_row = data.loc[best_index]
print(best_row)

print("\nBest Day")
print("Date: ", best_row["Date"])
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
# ==========================================
# RZA Mini File Handling Program (Step-through)
# ==========================================

file_name = "daily_rza_data_small.csv"

# 1) Load the file
data = pd.read_csv(file_name)

print("=== DATA LOADED ===")
print("Shape (rows, columns):", data.shape)
print("\nColumn headings:")
print(list(data.columns))
print("\nFirst 5 rows:")
print(data.head())

# 2) Convert Date column to real dates
data["Date"] = pd.to_datetime(data["Date"], errors="coerce")

print("\n=== AFTER DATE CONVERSION ===")
print(data[["Date", "Visitors"]].head())

# 3) Remove unreliable rows (Visitors == 0)
print("\n=== ROWS WHERE VISITORS == 0 (WILL BE REMOVED) ===")
print(data[data["Visitors"] == 0])

data = data[data["Visitors"] != 0]

print("\n=== AFTER REMOVING VISITORS == 0 ===")
print("New shape (rows, columns):", data.shape)

# 4) Create TotalRevenue
data["TotalRevenue"] = (
    data["TicketSales"]
    + data["GiftShopSales"]
    + data["CafeSales"]
    - data["Refunds"]
)

print("\n=== DATA WITH TOTAL REVENUE (FIRST 5 ROWS) ===")
print(data[["Date", "Visitors", "TotalRevenue"]].head())

# 5) Print summary totals
total_revenue = data["TotalRevenue"].sum()
average_revenue = data["TotalRevenue"].mean()

print("\n=== SUMMARY ===")
print("Total revenue for all days:", round(total_revenue, 2))
print("Average daily revenue:", round(average_revenue, 2))

# 6) Find best day (highest TotalRevenue)
best_index = data["TotalRevenue"].idxmax()
best_row = data.loc[best_index]

print("\n=== BEST DAY (HIGHEST TOTAL REVENUE) ===")
print("Date:", best_row["Date"])
print("Visitors:", best_row["Visitors"])
print("TotalRevenue:", round(best_row["TotalRevenue"], 2))

# 7) Simple line graph: TotalRevenue over time
data = data.sort_values("Date")

plt.plot(data["Date"], data["TotalRevenue"], label="Total Revenue")

# -------- REGRESSION LINE (y = mx + c) --------
x = np.arange(len(data))
y = data["TotalRevenue"]

m, c = np.polyfit(x, y, 1)
regression_line = m * x + c

plt.plot(data["Date"], regression_line, linestyle="--", label="Trend Line")
# ---------------------------------------------

plt.title("RZA Total Revenue Over Time (Mini)")
plt.xlabel("Date")
plt.ylabel("Total Revenue (£)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("rza_mini_revenue_over_time.png")
plt.show()

print("\nGraph saved as: rza_mini_revenue_over_time.png")

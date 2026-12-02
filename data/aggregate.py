print(" --- Exercise #1: Revenue by region ---")

import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

region_totals = df.groupby("region")["revenue"].sum().reset_index()
region_totals = region_totals.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_totals["region"], region_totals["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_totals["region"].iloc[0]
top_revenue = region_totals["revenue"].iloc[0]
print(f"The top region is {top_region} with ${top_revenue:,.2f} in revenue.")

print(" --- Exercise #2: Monthly revenue trend ---")

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#fbbf24")
plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

average_revenue = monthly["revenue"].mean()
peak_row = monthly["revenue"].idxmax()
peak_month_number = int(monthly["month"].iloc[peak_row])
peak_revenue = monthly["revenue"].iloc[peak_row]
percent_above = (peak_revenue - average_revenue) / average_revenue * 100

print(f"The peak month is {month_names[peak_month_number - 1]}, which is {percent_above:.1f}% above the monthly average.")

print(" --- Exercise #3: Order size distribution ---")

print(" --- Exercise #4: Your own business question ---")

print(" --- Exercise #5: Seaborn version ---")

print(" --- Exercise #6: Multiple aggregations ---")

print(" --- Exercise #7: Notebook tidy-up ---")
print(" --- Exercise #1: Revenue by region ---")

import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")
print(df.columns)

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

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#fbbf24", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()
print(f"Median order size: ${median_revenue:,.2f}")
print(f"Mean order size: ${mean_revenue:,.2f}")

if mean_revenue > median_revenue * 1.05:
    print("The distribution is skewed to the right so choosing the median would be better.")
elif mean_revenue < median_revenue * 0.95:
    print("The distribution is skewed to the left so choosing the median would be better.")
else:
    print("The distribution is approximately symmetric so it's fine to choose either the mean or the median.")

print(" --- Exercise #4: Your own business question ---")

# Which product category is ordered the most?
# Chart type: A bar chart because the question is categorical and we want to compare the amount of orders per category.

category_column = "product_category"

category_counts = df.groupby(category_column).size().reset_index(name="order_count")
category_counts = category_counts.sort_values("order_count", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(category_counts[category_column], category_counts["order_count"],
        color="#fbbf24", edgecolor="black")
plt.title("Number of Orders by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

top_category = category_counts[category_column].iloc[0]
top_count = category_counts["order_count"].iloc[0]
print(f"The most ordered category is {top_category} with {top_count:,} orders.")

print(" --- Exercise #5: Seaborn version ---")



print(" --- Exercise #6: Multiple aggregations ---")

print(" --- Exercise #7: Notebook tidy-up ---")
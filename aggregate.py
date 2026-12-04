# Self Assessment Questions

# 1. I think they can understand the key findings for q1, q2, and q4, but they may not understand q3 or its seaborn equivalent. The labeling on the x axis needs to be smaller since it is a little hard to see the bars.
# 2. 
# South drove $660,180.68 in revenue, which is ~29% above the regional average of ~$512,000.
# August drove ~$243,000 in revenue, which is 41.6% above the monthly average.
# The mean order size of $444.40 is 204.4% above the median of $145.99.
# 3. Seaborn version seems unclear because I did it for each original chart, but they all practically looked the same to me. It seems like I am doing something wrong.

import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

print(" --- Exercise #1: Revenue by region ---")

# Business question: Which region has the highest revenue?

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
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

top_region = region_totals["region"].iloc[0]
top_revenue = region_totals["revenue"].iloc[0]

print(f"The top region is {top_region} with ${top_revenue:,.2f} in revenue.")

print(" --- Exercise #2: Monthly revenue trend ---")

# Business question: Which month generated the most revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

month_names = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#fbbf24")
plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

average_revenue = monthly["revenue"].mean()
peak_row = monthly["revenue"].idxmax()
peak_month_number = int(monthly["month"].iloc[peak_row])
peak_revenue = monthly["revenue"].iloc[peak_row]
percent_above = (peak_revenue - average_revenue) / average_revenue * 100

print(f"The peak month is {month_names[peak_month_number - 1]}, which is {percent_above:.1f}% above the monthly average.")

print(" --- Exercise #3: Order size distribution ---")

# Business question: How are all of the orders distributed in terms of revenue?

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#fbbf24", edgecolor="#000000")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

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
        color="#fbbf24", edgecolor="#000000")
plt.title("Number of Orders by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

top_category = category_counts[category_column].iloc[0]
top_count = category_counts["order_count"].iloc[0]

print(f"The most ordered category is {top_category} with {top_count:,} orders.")

print(" --- Exercise #5: Seaborn version ---")

# Seaborn version of the q3 chart

# Business question (repeated from exercise #3): How are all of the orders distributed in terms of revenue?

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20, color="#fbbf24")
plt.title("Distribution of Order Size (Seaborn)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q5_seaborn_order_distribution.png", dpi=150)
plt.show()

print(" --- Exercise #6: Multiple aggregations ---")

region_summary = df.groupby("region")["revenue"].agg(
    total_revenue="sum",
    order_count="count"
).reset_index()

region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]

print(region_summary)

most_orders_row = region_summary["order_count"].idxmax()
highest_avg_row = region_summary["avg_order_value"].idxmax()

print(f"Most orders: {region_summary['region'].iloc[most_orders_row]}")
print(f"Highest average order value: {region_summary['region'].iloc[highest_avg_row]}")

# Exercise #7 was done throughout for exercises #1-#5.
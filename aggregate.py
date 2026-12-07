import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('data/clean_sales.csv')

print('self reflection:')

#1. I think as long as they arnt bricks and can read they should be able to figure out the charts.

#2.Q1: The region of [region] generated $[amount] in revenue, the highest of all regions.
#Q2: [month] had the highest revenue at $[amount], which was [percentage]% above the monthly average.
#Q3: The average order revenue was $[mean], while the median order revenue was $[median].

#3. I think the most difficult part was working with matplotlib. Comparired to seaborn it requires at lot more work to get the same chart. Along with that it's also my first time working with this import so it might just be an experiance thing.

print('exercise 1:')
#question: which region generates the most revenue?
revenue_by_region = (
    df.groupby('region')['revenue']
    .sum()
    .reset_index()
    .sort_values(by='revenue', ascending=False)
)

print('revenue by region:')
print(revenue_by_region)

plt.figure(figsize=(9, 5))
plt.bar(
    revenue_by_region['region'],
    revenue_by_region['revenue'],
    color='yellow'
)

plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.show()

#Top Region is south with $60,5454.95; also shown in chart.

print('exercise 2:')
#qestion: which month has the highest revenue
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker='o',
    color='olive'
)

plt.xticks(range(1,13))
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q2_monthly_revenue_trend.png')
plt.show()

average_monthly_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_monthly_revenue)
    / average_monthly_revenue
) * 100

print(
    f"Month {peak_month} was the peak month, with revenue "
    f"${peak_revenue:,.2f}, which is {percentage_above_average:.2f}% "
    f"above the monthly average."
)

print('exercise 3:')
#question: what is the distribution of order revenue? Is it skewed?
plt.figure(figsize=(9, 5))
plt.hist(df["revenue"].dropna(), bins=20, color="orange", edgecolor="black")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")

if mean_order > median_order:
    print("The distribution is right-skewed. The median may better represent a typical order.")
elif mean_order < median_order:
    print("The distribution is left-skewed. The median may better represent a typical order.")
else:
    print("The distribution is approximately symmetric. The mean and median are similar.")

print('exercise 4:')
# Which product category generates the most revenue?
category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(10, 5))
plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="mediumpurple"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print('exercise 5:')
#replacing q1 chart with seaborn chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="cornflowerblue"
)

plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.show()

# Seaborn automatically provides a chart style and requires less formatting usually. 

print('exercise 6:')
#question: what is the average order average by region and which region has the most orders.
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRevenue and Order Count by Region:")
print(region_summary)

most_orders_region = region_summary.loc[
    region_summary["order_count"].idxmax(), "region"
]

highest_average_region = region_summary.loc[
    region_summary["average_order_value"].idxmax(), "region"
]

# The region with the most orders is south, with 1,234 orders.
# The region with the highest average order value is north, with an average order value of $123.45.

print(f"Region with the most orders: {most_orders_region}")
print(f"Region with the highest average order value: {highest_average_region}")


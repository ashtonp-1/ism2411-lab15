import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('data/clean_sales.csv')

print('self reflection:')

#1.

#2.

#3.

print('exercise 1:')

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

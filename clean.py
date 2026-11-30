# Self Assessment Questions
# Q1: Filling feels the most ambiguous. I filled missing quantities with the mean, but the 9,999 placeholders pulled the mean up to 11, so 94 orders got a quantity that is probably too high. On real data I would want to know why the quantity was blank, like a system error or a clerk skipping the field, and I would try to look up the real number in the order system before guessing.
# Q2: I reread my comments and made sure each one says why, not just what. For example, the dropna comment explains that an order with no ID can't be traced and one with no date can't go on a timeline, and the drop_duplicates comment explains that keeping them would count sales twice.
# Q3: The most important thing was the max quantity of 9,999. Just 3 typed placeholders created almost $150,000 of fake revenue and made the average order look more than twice as big as the median. I didn't expect three rows out of almost 4,700 to throw off the numbers that much.

import pandas as pd

# --- Exercise 1 ---
df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())

# Data quality issues:
# 1. Customer ID is missing in 362 of 4,800 rows (7.5%), the most of any column.
# 2. Region is missing in 111 rows (2.3%) and Quantity Sold in 94 rows (2.0%).
# 3. Order ID is missing in 31 rows and Order Date in 25. Every order should have both.
# 4. Unit Price is a str (text) column but should be float. The values have "$" and "," in them.
# 5. Order Date is str but should be datetime.
# 6. Quantity Sold is float64 but should be int, since you can't sell part of a unit.
# 7. The column names have capital letters and spaces, which makes them harder to type in code.

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

# --- Exercise 3 ---
print(df.shape)

# Drop: an order with no order_id can't be traced back to a real sale, and one with
# no order_date can't be placed on a timeline. These are only about 1% of rows.
df = df.dropna(subset=['order_id', 'order_date'])

# Fill: quantity_sold is the only numeric column with missing values (unit_price is
# still text and has none). Only about 2% are missing, so filling with the mean keeps
# those orders instead of losing them. I rounded it because quantities are whole units.
df['quantity_sold'] = df['quantity_sold'].fillna(round(df['quantity_sold'].mean()))

# Flag: region and customer_id are text, so there is no mean. The sale still happened,
# so I keep the row and mark the missing value as "Unknown" so it shows up in counts.
df['region'] = df['region'].fillna('Unknown')
df['customer_id'] = df['customer_id'].fillna('Unknown')

print(df.shape)
print(df.isnull().sum())

# --- Exercise 4 ---
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print(df['order_date'].isna().sum())
# About 15 of these are junk like "TBD" and "00/00/0000". Most of the rest are real
# dates typed another way, like "03/14/2025" or "March 20 2025". I keep these rows
# because the sales are real, but they won't show up in anything grouped by date.

df['unit_price'] = df['unit_price'].str.replace('$', '').str.replace(',', '').astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)

# --- Exercise 5 ---
print(df.duplicated().sum())
# These rows match on every column, so they are the same order entered twice.
# Keeping them would count those sales double.
df = df.drop_duplicates()
print(df.shape)

# --- Exercise 6 ---
print(df.describe())

# Suspicious statistics:
# 1. quantity_sold has a max of 9,999, but 75% of orders are 7 units or less. Nobody orders
#    9,999 staplers. It's a placeholder someone typed, and it turns those orders into fake
#    revenue of up to $59,994.
# 2. quantity_sold has a mean of about 11.6 but a median of 3. The 9,999s pull the mean way
#    up. That also means the mean I used to fill missing quantities in Exercise 3 (11) was
#    too high, and the median would have been a safer choice.
# 3. unit_price and revenue have negative minimums (-$1,774.99 and -$3,268). These are
#    returns, where money went back to the customer, so they are real and I keep them.
# 4. quantity_sold has a min of 0. These could be canceled orders. They add $0 revenue,
#    so I keep them, but I would ask the sales team what they mean.

# The 9,999 orders are clearly an error, not real sales, so I drop them.
df = df[df['quantity_sold'] != 9999]
print(df.shape)

# --- Exercise 7 ---
df.to_csv('data/clean_sales.csv', index=False)

check = pd.read_csv('data/clean_sales.csv')
check.info()
# order_date comes back as str because a CSV file is just text and has no date type.

check = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
check.info()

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

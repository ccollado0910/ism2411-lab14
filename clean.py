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

import pandas as pd

# Load dataset
df = pd.read_csv("customer_order.csv")

# Shape before cleaning
print("Shape BEFORE cleaning:", df.shape)

# 1. Missing values report
print("\nMissing values report:")
print(df.isna().sum())

# 2. Fill missing numeric values with median
numeric_cols = df.select_dtypes(include='number').columns

for col in numeric_cols:
    median_value = df[col].median()
    df[col].fillna(median_value, inplace=True)

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Shape after cleaning
print("\nShape AFTER cleaning:", df.shape)

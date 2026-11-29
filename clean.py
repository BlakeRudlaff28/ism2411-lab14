import pandas as pd
# REFLECTIONS
# 1. I think dropping missing Order IDs and dates was the hardest
# decision because I don't know if those sales were actually mistakes.
# I would want to know more about the orders before deleting them.
#
# 2. I tried to add comments explaining why I made certain choices,
# like filling in missing quantities and removing duplicates.
# This way someone else could understand what I was doing.
#
# 3. I didn't expect there to be so many missing values and duplicates.
# I was also surprised to see negative revenues, but those could
# be from customers returning products.

# Load the messy sales data
df = pd.read_csv("data/messy_sales.csv")

# Data quality issues:
# 1. Some Order IDs and Order Dates are missing.
# 2. Many Customer IDs and Regions are missing.
# 3. Unit Price is stored as text instead of a number.
# 4. Quantity Sold contains missing values.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Fill missing quantities with the column mean
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

# Drop rows missing essential identifiers
df = df.dropna(subset=["order_id", "order_date"])

# Fix order dates
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce", format="mixed"
)
print("Invalid dates:", df["order_date"].isna().sum())
# Remove rows with invalid dates
df = df.dropna(subset=["order_date"])
# Fix unit price
df["unit_price"] = (
    df["unit_price"].str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Fix quantity
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)
# Check for and remove duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)
# Review summary statistics
print("\nSUMMARY STATISTICS:")
print(df.describe())

# Remove placeholder quantities
df = df[df["quantity_sold"] != 9999]
print("\nShape after removing placeholder quantities:", df.shape)
# Review summary statistics
print("\nSUMMARY STATISTICS:")
print(df.describe())

# Remove placeholder quantities
df = df[df["quantity_sold"] != 9999]

print("\nShape after removing placeholder quantities:", df.shape)
# Suspicious values:
# 1. Quantity Sold has a maximum of 9999, which is a placeholder.
# 2. Negative revenues may represent customer returns, so keep them.

# Remove placeholder quantities
df = df[df["quantity_sold"] != 9999]

print("\nShape after removing placeholders:", df.shape)

# Save the cleaned data
df.to_csv("data/clean_sales.csv", index=False)

# Reload the cleaned file
cleaned_df = pd.read_csv("data/clean_sales.csv")

print("\nRELOADED DATA:")
cleaned_df.info()

# Confirm date type
cleaned_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nCONFIRM DATE TYPE:")
cleaned_df.info()  

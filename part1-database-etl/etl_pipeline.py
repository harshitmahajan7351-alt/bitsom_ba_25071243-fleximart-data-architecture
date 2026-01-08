# ============================================
# FlexiMart ETL Pipeline
# Part 1 – Task 1.1
# Beginner Friendly Version
# ============================================

import pandas as pd

# --------------------------------------------
# File paths
# --------------------------------------------
CUSTOMERS_FILE = "../data/customers_raw.csv"
PRODUCTS_FILE = "../data/products_raw.csv"
SALES_FILE = "../data/sales_raw.csv"

# --------------------------------------------
# EXTRACT STEP
# --------------------------------------------
customers_df = pd.read_csv(CUSTOMERS_FILE)
products_df = pd.read_csv(PRODUCTS_FILE)
sales_df = pd.read_csv(SALES_FILE)

print("Customers records:", len(customers_df))
print("Products records:", len(products_df))
print("Sales records:", len(sales_df))

# --------------------------------------------
# TRANSFORM STEP 1: Remove duplicates
# --------------------------------------------
customers_df = customers_df.drop_duplicates()
products_df = products_df.drop_duplicates()
sales_df = sales_df.drop_duplicates()

print("\nDuplicates removed")

# --------------------------------------------
# TRANSFORM STEP 2: Basic missing value handling
# --------------------------------------------
customers_df["email"] = customers_df["email"].fillna("not_provided")
products_df["price"] = products_df["price"].fillna(0)
products_df["stock_quantity"] = products_df["stock_quantity"].fillna(0)

sales_df = sales_df.dropna(subset=["customer_id", "product_id"])

print("Missing values handled")

# --------------------------------------------
# TRANSFORM STEP 3: Clean phone numbers
# --------------------------------------------
def clean_phone(phone):
    phone = str(phone)
    phone = phone.replace("+91", "").replace("-", "").replace(" ", "")
    if phone.startswith("0"):
        phone = phone[1:]
    return phone

customers_df["phone"] = customers_df["phone"].apply(clean_phone)

# --------------------------------------------
# TRANSFORM STEP 4: Standardize dates
# --------------------------------------------
customers_df["registration_date"] = pd.to_datetime(
    customers_df["registration_date"], errors="coerce", dayfirst=True
)

sales_df["transaction_date"] = pd.to_datetime(
    sales_df["transaction_date"], errors="coerce", dayfirst=True
)

print("Phone numbers and dates standardized")

# --------------------------------------------
# LOAD STEP: Save cleaned CSV files
# --------------------------------------------
customers_df.to_csv("customers_clean.csv", index=False)
products_df.to_csv("products_clean.csv", index=False)
sales_df.to_csv("sales_clean.csv", index=False)

print("\nClean data saved successfully")

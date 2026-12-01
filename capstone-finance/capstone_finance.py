"""
ISM2411 Capstone — Finance Analysis
Author: Your Name
Date: December 1, 2026

Business Questions:
  1.
  2.
  3.

AI Disclosure: AI assistance used for Python syntax and debugging.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# ── 1. LOAD ───────────────────────────────────────────────────

DATA_FILE = "data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)

print("Raw shape:" , df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
#Standardize column names
df.columns = df.columns.str.lower().str.replace(" ","_")
df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce")

df["loan_amount"] = df["loan_amount"].str.replace("$", "", regex=False)
df["loan_amount"] = df["loan_amount"].str.replace(",", "", regex=False)
df["loan_amount"] = pd.to_numeric(df["loan_amount"], errors="coerce")

df["profit"] = df["profit"].str.replace("$", "", regex=False)
df["profit"] = df["profit"].str.replace(",", "", regex=False)
df["profit"] = pd.to_numeric(df["profit"], errors="coerce")

print("Updated Columns:")
print(df.columns)

print("Application Dates")
print(df["application_date"].head(15))

print("Loan Amounts")
print(df["loan_amount"].head(15))

print("Profits")
print(df["profit"].head(15))

print("Numeric Summary")
print(df.describe())

print("Negative Loan Amounts:" , (df["loan_amount"]<0).sum())
print("Negative Profits:" ,(df["profit"]<0).sum())
print("Rows with 9999 employees:" ,(df["employees"] == 9999).sum())

# Remove impossible employee values
# Reason: 9999 is an unrealistic employee count for a small business
df = df[df["employees"] != 9999]

# Fill missing regions with Unknown
# Reason: keep these loan records instead of deleting them
df["region"] = df["region"].fillna("Unknown")

# Standardize industry names
# Reason: remove extra spaces and inconsistent capitalization
df["industry"] = df["industry"].str.strip().str.title()

# Correct industry spelling mistakes
df["industry"] = df["industry"].replace(
    {"Resturants": "Restaurants", "Constrction": "Construction"}
)

# Remove exact duplicate rows
# Reason: duplicate records should not be counted twice
df = df.drop_duplicates()

print("Clean shape:", df.shape)
print("Missing values after cleaning:")
print(df.isnull().sum())

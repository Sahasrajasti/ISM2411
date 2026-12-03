"""
ISM2411 Capstone — Finance Analysis
Author: Sahasra
Date: December 1, 2026

Business Questions:
  1. Which industries have the highest average loan amounts?
  2. What is the distribution of loan statuses?
  3. Which regions generate the highest average profit?

AI Disclosure: AI assistance used for Python syntax and debugging and aiding in the business questions.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ── 1. LOAD ───────────────────────────────────────────────────

DATA_FILE = "/Users/sahasrajasti/Documents/ism2411/capstone-finance/data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)

print("Raw shape:" , df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────

#Standardize column names
# Reason: lowercase names with underscores are easier to reuse in Python

df.columns = df.columns.str.lower().str.replace(" ","_")
# Convert application dates and turn invalid dates into missing values
# Reason: invalid dates cannot be used in date-based analysis

df["application_date"] = pd.to_datetime(df["application_date"], errors="coerce")

# Clean loan amounts by removing dollar signs and commas
# Reason: currency symbols and commas prevent clean calculations

df["loan_amount"] = df["loan_amount"].str.replace("$", "", regex=False)
df["loan_amount"] = df["loan_amount"].str.replace(",", "", regex=False)
df["loan_amount"] = pd.to_numeric(df["loan_amount"], errors="coerce")

# Clean profit values by removing dollar signs and commas
# Reason: convert profit values into numbers easier for analysis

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

# Keep negative profits 
# Reason: They represent actual bank losses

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
# Reason: combine misspelled categories with their correct industry names to organize code better

df["industry"] = df["industry"].replace(
    {"Resturants": "Restaurants", "Constrction": "Construction"}
)

# Remove exact duplicate rows
# Reason: duplicate records should not be counted twice

df = df.drop_duplicates()
print("Clean shape:", df.shape)

print("Missing values before filling credit scores:")
print(df.isnull().sum())

# Fill missing credit scores with the median
# Reason: the median is less affected by unusually high or low credit scores

df["credit_score"] = df["credit_score"].fillna(df["credit_score"].median())

print("Missing values after cleaning:")
print(df.isnull().sum())
print("Final Clean Shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────

df["application_month"] = df["application_date"].dt.month
df["application_quarter"] = df["application_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────

print("Descriptive Statistics:")
print(df.describe())

print("Loan Status Counts:")
print(df["loan_status"].value_counts())

print("Average Loan Amount by Industry:")
print(df.groupby("industry")["loan_amount"].mean().sort_values(ascending=False))

print("Average Profit by Region:")
print(df.groupby("region")["profit"].mean().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which industries have the highest average loan amounts?

industry_loans = df.groupby("industry")["loan_amount"].mean().sort_values(ascending=False)
print("Average Loan by Industry: ")
print(industry_loans)

plt.figure(figsize=(10, 6))
sns.barplot(x=industry_loans.index, y=industry_loans.values)
plt.title("Average Loan Amount by Industry")
plt.xlabel("Industry")
plt.ylabel("Average Loan Amount ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("/Users/sahasrajasti/Documents/ism2411/capstone-finance/charts/average_loan_by_industry.png")
plt.show()

# Healthcare had the highest average loan amount at approximately $105,367.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# What is the distribution of loan statuses?

loan_status_counts = df["loan_status"].value_counts()

print("Loan Status Distribution:")
print(loan_status_counts)

plt.figure(figsize=(8, 6))
sns.barplot(x=loan_status_counts.index, y=loan_status_counts.values)
plt.title("Distribution of Loan Statuses")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")
plt.tight_layout()
plt.savefig("/Users/sahasrajasti/Documents/ism2411/capstone-finance/charts/loan_status_distribution.png")
plt.show()

# Current loans made up the largest group, with 3,341 loans.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────

# Which regions generate the highest average profit?

regional_profit = df.groupby("region")["profit"].mean().sort_values(ascending=False)

print("Average Profit by Region:")
print(regional_profit)

plt.figure(figsize=(10, 6))
sns.barplot(x=regional_profit.index, y=regional_profit.values)
plt.title("Average Profit by Region")
plt.xlabel("Region")
plt.ylabel("Average Profit ($)")
plt.tight_layout()
plt.savefig("/Users/sahasrajasti/Documents/ism2411/capstone-finance/charts/average_profit_by_region.png")
plt.show()

# Tampa Bay had the highest average profit at approximately $225.82.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────

# Save the cleaned dataset for perhaps future use and analysis

df.to_csv("/Users/sahasrajasti/Documents/ism2411/capstone-finance/data/clean_data.csv", index=False)
print("Capstone complete. Clean data saved to data/clean_data.csv")


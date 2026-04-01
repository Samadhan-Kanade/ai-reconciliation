import pandas as pd

platform_df = pd.read_csv("data/platform_transactions.csv")
bank_df = pd.read_csv("data/bank_settlements.csv")

platform_df["transaction_date"] = pd.to_datetime(platform_df["transaction_date"])
bank_df["settlement_date"] = pd.to_datetime(bank_df["settlement_date"])

# 1. Transactions in platform but missing in bank
missing_in_bank = platform_df[~platform_df["txn_id"].isin(bank_df["txn_id"])]

# 2. Transactions in bank but missing in platform
missing_in_platform = bank_df[~bank_df["txn_id"].isin(platform_df["txn_id"])]

# 3. Next month settlements
merged_df = pd.merge(platform_df, bank_df, on="txn_id", how="inner")
next_month_settlements = merged_df[
    merged_df["transaction_date"].dt.month != merged_df["settlement_date"].dt.month
]

# 4. Duplicate bank entries
duplicate_bank = bank_df[bank_df.duplicated(subset=["txn_id"], keep=False)]

# 5. Rounding difference
platform_total = round(platform_df["amount"].sum(), 3)
bank_total = round(bank_df["settled_amount"].sum(), 3)
rounding_difference = round(platform_total - bank_total, 3)

print("\n=== RECONCILIATION REPORT ===\n")

print("1. Missing in bank:")
print(missing_in_bank if not missing_in_bank.empty else "None")

print("\n2. Missing in platform:")
print(missing_in_platform if not missing_in_platform.empty else "None")

print("\n3. Next month settlements:")
print(next_month_settlements[["txn_id", "transaction_date", "settlement_date", "amount", "settled_amount"]] if not next_month_settlements.empty else "None")

print("\n4. Duplicate bank entries:")
print(duplicate_bank if not duplicate_bank.empty else "None")

print("\n5. Total platform amount:", platform_total)
print("6. Total bank settled amount:", bank_total)
print("7. Rounding / reconciliation difference:", rounding_difference)
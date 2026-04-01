import streamlit as st
import pandas as pd

st.title("Payment Reconciliation Dashboard")

platform_df = pd.read_csv("data/platform_transactions.csv")
bank_df = pd.read_csv("data/bank_settlements.csv")

platform_df["transaction_date"] = pd.to_datetime(platform_df["transaction_date"])
bank_df["settlement_date"] = pd.to_datetime(bank_df["settlement_date"])

missing_in_bank = platform_df[~platform_df["txn_id"].isin(bank_df["txn_id"])]
missing_in_platform = bank_df[~bank_df["txn_id"].isin(platform_df["txn_id"])]

merged_df = pd.merge(platform_df, bank_df, on="txn_id", how="inner")
next_month_settlements = merged_df[
    merged_df["transaction_date"].dt.month != merged_df["settlement_date"].dt.month
]

duplicate_bank = bank_df[bank_df.duplicated(subset=["txn_id"], keep=False)]

platform_total = round(platform_df["amount"].sum(), 3)
bank_total = round(bank_df["settled_amount"].sum(), 3)
rounding_difference = round(platform_total - bank_total, 3)

st.subheader("1. Platform Transactions")
st.dataframe(platform_df)

st.subheader("2. Bank Settlements")
st.dataframe(bank_df)

st.subheader("3. Missing in Bank")
st.dataframe(missing_in_bank)

st.subheader("4. Missing in Platform")
st.dataframe(missing_in_platform)

st.subheader("5. Next Month Settlements")
st.dataframe(next_month_settlements[["txn_id", "transaction_date", "settlement_date", "amount", "settled_amount"]])

st.subheader("6. Duplicate Bank Entries")
st.dataframe(duplicate_bank)

st.subheader("7. Summary")
st.write("Total Platform Amount:", platform_total)
st.write("Total Bank Settled Amount:", bank_total)
st.write("Reconciliation Difference:", rounding_difference)
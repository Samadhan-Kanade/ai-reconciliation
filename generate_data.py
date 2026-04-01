import pandas as pd
import os

os.makedirs("data", exist_ok=True)

platform_data = [
    ["TXN001", "C001", "2026-03-01", 100.00, "success", "payment"],
    ["TXN002", "C002", "2026-03-02", 250.50, "success", "payment"],
    ["TXN003", "C003", "2026-03-30", 499.99, "success", "payment"],
    ["TXN004", "C004", "2026-03-31", 300.00, "success", "payment"],
    ["TXN005", "C005", "2026-03-15", 150.25, "success", "payment"],
    ["TXN006", "C006", "2026-03-20", 99.99, "success", "payment"],
    ["TXN007", "C007", "2026-03-10", 50.00, "success", "payment"],
    ["TXN008", "C008", "2026-03-18", 75.75, "success", "payment"],
    ["TXN009", "C009", "2026-03-25", 120.10, "success", "payment"],
    ["TXN010", "C010", "2026-03-28", 220.40, "success", "payment"],
    ["TXN011", "C011", "2026-03-29", 10.015, "success", "payment"],
    ["TXN012", "C012", "2026-03-29", 10.015, "success", "payment"],
    ["TXN013", "C013", "2026-03-29", 10.015, "success", "payment"],
    ["TXN014", "C014", "2026-03-27", 80.00, "success", "payment"],
    ["TXN015", "C015", "2026-03-26", 60.00, "success", "payment"]
]

bank_data = [
    ["BNK001", "TXN001", "2026-03-02", 100.00, "payment"],
    ["BNK002", "TXN002", "2026-03-03", 250.50, "payment"],
    ["BNK003", "TXN003", "2026-03-31", 499.99, "payment"],
    ["BNK004", "TXN004", "2026-04-01", 300.00, "payment"],
    ["BNK005", "TXN005", "2026-03-16", 150.25, "payment"],
    ["BNK006", "TXN006", "2026-03-21", 99.99, "payment"],
    ["BNK007", "TXN007", "2026-03-11", 50.00, "payment"],
    ["BNK008", "TXN008", "2026-03-19", 75.75, "payment"],
    ["BNK009", "TXN009", "2026-03-26", 120.10, "payment"],
    ["BNK010", "TXN010", "2026-03-29", 220.40, "payment"],
    ["BNK011", "TXN011", "2026-03-30", 10.01, "payment"],
    ["BNK012", "TXN012", "2026-03-30", 10.01, "payment"],
    ["BNK013", "TXN013", "2026-03-30", 10.01, "payment"],
    ["BNK014", "TXN014", "2026-03-28", 80.00, "payment"],
    ["BNK015", "TXN014", "2026-03-28", 80.00, "payment"],
    ["BNK016", "TXN999", "2026-03-30", -50.00, "refund"]
]

platform_df = pd.DataFrame(platform_data, columns=[
    "txn_id", "customer_id", "transaction_date", "amount", "status", "type"
])

bank_df = pd.DataFrame(bank_data, columns=[
    "bank_ref", "txn_id", "settlement_date", "settled_amount", "type"
])

platform_df.to_csv("data/platform_transactions.csv", index=False)
bank_df.to_csv("data/bank_settlements.csv", index=False)

print("Sample CSV files created successfully in data folder.")
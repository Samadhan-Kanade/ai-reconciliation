# AI Reconciliation Project

## Problem
A payments company’s books do not balance at month end because platform transactions and bank settlements do not fully match.

## Objective
Identify reconciliation gaps between platform transaction records and bank settlement records.

## Assumptions
- Every platform transaction has a unique transaction ID.
- Most bank settlements should match a platform transaction.
- Settlements may happen 1–2 days after the transaction.
- Some transactions near month-end may settle in the next month.
- Duplicate entries are data issues.
- Refunds may appear without matching original transactions.
- Small rounding differences may happen in totals.

## Files
- `generate_data.py` → creates sample CSV data
- `reconcile.py` → prints reconciliation report in terminal
- `app.py` → Streamlit dashboard
- `test_cases.txt` → test validation points
- `data/platform_transactions.csv`
- `data/bank_settlements.csv`

## How to Run
```bash
python generate_data.py
python reconcile.py
streamlit run app.py
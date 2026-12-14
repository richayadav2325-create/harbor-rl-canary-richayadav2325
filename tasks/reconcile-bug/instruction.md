# Payment Transaction Reconciliation

Fix `/app/reconcile.py` so it correctly processes a payment CSV file and prints a JSON summary.

## Input
The program receives one CSV file with these columns:

- tx_id
- timestamp
- amount
- status

Timestamps are ISO-8601 timestamps and may contain different timezone offsets.

## Business Rules

1. The program must accept one CSV file path as a command-line argument.
2. Only transactions with status VALID contribute to total_valid_amount and valid_count.
3. Transactions with status FAILED contribute to failed_count.
4. PENDING transactions must not contribute to either count or the total.
5. If a tx_id appears more than once, keep only the transaction with the latest timestamp.
6. Compare timestamps by their actual chronological instant, accounting for timezone offsets.
7. If duplicate records have exactly the same timestamp, keep the last occurrence in the CSV.
8. Amounts must be processed accurately as decimal values.
9. Print a JSON object with exactly these keys:
   - total_valid_amount
   - valid_count
   - failed_count

The program should handle empty CSV files and must not crash on valid input.

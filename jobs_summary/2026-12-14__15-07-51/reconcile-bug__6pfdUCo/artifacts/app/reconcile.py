import csv
import datetime
import json
import sys
from decimal import Decimal

def main():
    if len(sys.argv) != 2:
        print("Usage: python reconcile.py input.csv", file=sys.stderr)
        return 1

    latest = {}
    with open(sys.argv[1], newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tx = row.get("tx_id", "").strip()
            if not tx:
                continue
            timestamp_str = row.get("timestamp", "")
            dt = datetime.datetime.fromisoformat(timestamp_str)
            
            if tx not in latest:
                latest[tx] = (dt, row)
            else:
                prev_dt, prev_row = latest[tx]
                if dt >= prev_dt:
                    latest[tx] = (dt, row)

    total = Decimal("0")
    valid = 0
    failed = 0

    for dt, row in latest.values():
        status = row.get("status", "").strip().upper()
        if status == "VALID":
            amount = Decimal(row.get("amount", "0"))
            total += amount
            valid += 1
        elif status == "FAILED":
            failed += 1

    print(json.dumps({
        "total_valid_amount": float(total),
        "valid_count": valid,
        "failed_count": failed
    }))
    return 0

if __name__ == "__main__":
    sys.exit(main())

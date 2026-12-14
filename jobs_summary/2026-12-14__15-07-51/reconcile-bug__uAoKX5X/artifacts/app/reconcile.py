import csv
import json
import sys
from decimal import Decimal
from datetime import datetime

def main():
    if len(sys.argv) != 2:
        print("Usage: python reconcile.py input.csv")
        return 1

    latest = {}
    with open(sys.argv[1], newline="") as f:
        for row in csv.DictReader(f):
            tx = row["tx_id"].strip()
            if not tx:
                continue
            try:
                dt = datetime.fromisoformat(row["timestamp"])
            except Exception:
                continue
            
            if tx not in latest or dt >= latest[tx][0]:
                latest[tx] = (dt, row)

    total = Decimal("0")
    valid = 0
    failed = 0

    for dt, row in latest.values():
        status = row["status"].strip().upper()
        if status == "VALID":
            total += Decimal(row["amount"])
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

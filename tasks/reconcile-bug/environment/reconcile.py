import csv
import json
import sys
from decimal import Decimal

def main():
    if len(sys.argv) != 3:
        print("Usage: python reconcile.py input.csv")
        return 1

    latest = {}
    with open(sys.argv[1], newline="") as f:
        for row in csv.DictReader(f):
            tx = row["tx_id"].strip()
            if not tx:
                continue
            if tx not in latest or row["timestamp"] > latest[tx]["timestamp"]:
                latest[tx] = row

    total = Decimal("0")
    valid = 0
    failed = 0

    for row in latest.values():
        status = row["status"].upper()
        if status in ("VALID", "PENDING"):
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

#!/bin/bash
cat > /app/reconcile.py <<'PY'
import csv
import json
import sys
from datetime import datetime
from decimal import Decimal

def main():
    if len(sys.argv) != 2:
        print("Usage: python /app/reconcile.py input.csv", file=sys.stderr)
        return 1

    latest = {}

    with open(sys.argv[1], newline="") as f:
        for row in csv.DictReader(f):
            try:
                tx_id = row["tx_id"].strip()
                timestamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
                amount = Decimal(row["amount"])
                status = row["status"].strip().upper()

                if not tx_id or timestamp.tzinfo is None:
                    continue

                timestamp = timestamp.timestamp()

                if tx_id not in latest or timestamp >= latest[tx_id][0]:
                    latest[tx_id] = (timestamp, amount, status)
            except (KeyError, ValueError, TypeError):
                continue

    total = Decimal("0")
    valid_count = 0
    failed_count = 0

    for _, amount, status in latest.values():
        if status == "VALID":
            total += amount
            valid_count += 1
        elif status == "FAILED":
            failed_count += 1

    print(json.dumps({
        "total_valid_amount": float(total),
        "valid_count": valid_count,
        "failed_count": failed_count
    }))
    return 0

if __name__ == "__main__":
    sys.exit(main())
PY

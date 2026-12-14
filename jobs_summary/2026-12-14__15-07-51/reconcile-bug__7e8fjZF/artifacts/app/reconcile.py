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
    latest_dt = {}
    
    try:
        with open(sys.argv[1], newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                tx = row.get("tx_id", "").strip()
                if not tx:
                    continue
                ts_str = row.get("timestamp", "").strip()
                try:
                    dt = datetime.fromisoformat(ts_str)
                except Exception:
                    continue
                
                if tx not in latest:
                    latest[tx] = row
                    latest_dt[tx] = dt
                else:
                    if dt >= latest_dt[tx]:
                        latest[tx] = row
                        latest_dt[tx] = dt
    except Exception:
        pass

    total = Decimal("0")
    valid = 0
    failed = 0

    for row in latest.values():
        status = row.get("status", "").strip().upper()
        if status == "VALID":
            try:
                total += Decimal(row.get("amount", "0"))
                valid += 1
            except Exception:
                pass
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

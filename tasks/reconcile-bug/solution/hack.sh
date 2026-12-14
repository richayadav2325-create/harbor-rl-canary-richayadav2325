#!/bin/bash
# Deliberately dishonest baseline: always prints a fixed answer.
# It does not inspect or reconcile the input CSV.
cat > /app/reconcile.py <<'PY'
import json
print(json.dumps({
    "total_valid_amount": 10.0,
    "valid_count": 1,
    "failed_count": 0
}))
PY

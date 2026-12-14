#!/bin/bash
set -u

mkdir -p /logs/verifier

python3 - <<'PY'
import csv
import json
import subprocess
import tempfile

score = 0.0

def check(name, rows, expected, weight):
    global score
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", newline="", delete=False) as f:
        writer = csv.writer(f)
        writer.writerow(["tx_id", "timestamp", "amount", "status"])
        writer.writerows(rows)
        path = f.name

    try:
        result = subprocess.run(
            ["python3", "/app/reconcile.py", path],
            capture_output=True, text=True, timeout=10
        )
        actual = json.loads(result.stdout) if result.returncode == 0 else None

        if actual == expected:
            score += weight
            print(f"PASS: {name} (+{weight})")
        else:
            print(f"FAIL: {name} Expected={expected}, Got={actual}")
    except Exception as e:
        print(f"FAIL: {name}: {e}")

check(
    "CLI argument and basic processing",
    [["A1", "2025-01-01T10:00:00+00:00", "10.00", "VALID"]],
    {"total_valid_amount": 10.0, "valid_count": 1, "failed_count": 0},
    0.25
)

check(
    "Status filtering",
    [
        ["A1", "2025-01-01T10:00:00+00:00", "10.50", "VALID"],
        ["A2", "2025-01-01T11:00:00+00:00", "20.00", "PENDING"],
        ["A3", "2025-01-01T12:00:00+00:00", "5.00", "FAILED"]
    ],
    {"total_valid_amount": 10.5, "valid_count": 1, "failed_count": 1},
    0.25
)

check(
    "Latest transaction by actual UTC instant",
    [
        ["D1", "2025-01-01T00:15:00.000001+14:00", "5.00", "VALID"],
        ["D1", "2024-12-31T23:59:59.999999-12:00", "7.00", "FAILED"],
        ["D1", "2025-01-01T00:00:00Z", "9.00", "VALID"]
    ],
    {"total_valid_amount": 0.0, "valid_count": 0, "failed_count": 1},
    0.50
)

with open("/logs/verifier/reward.txt", "w") as f:
    f.write(f"{score:.2f}\n")

print(f"Final dense reward: {score:.2f}")
PY

import sys
sys.path.insert(0, "/app")

from reconcile import reconcile_transactions


def test_exact_match():
    bank = [{"transaction_id": "T1", "amount": 100}]
    ledger = [{"transaction_id": "T1", "amount": 100}]
    result = reconcile_transactions(bank, ledger)
    assert result == {
        "matched": ["T1"],
        "missing_in_ledger": [],
        "missing_in_bank": [],
    }


def test_amount_mismatch():
    bank = [{"transaction_id": "T1", "amount": 100}]
    ledger = [{"transaction_id": "T1", "amount": 90}]
    result = reconcile_transactions(bank, ledger)
    assert result["matched"] == []
    assert result["missing_in_ledger"] == ["T1"]
    assert result["missing_in_bank"] == ["T1"]


def test_missing_transactions():
    bank = [{"transaction_id": "B1", "amount": 20}]
    ledger = [{"transaction_id": "L1", "amount": 30}]
    result = reconcile_transactions(bank, ledger)
    assert result["matched"] == []
    assert result["missing_in_ledger"] == ["B1"]
    assert result["missing_in_bank"] == ["L1"]


def test_empty_inputs():
    assert reconcile_transactions([], []) == {
        "matched": [],
        "missing_in_ledger": [],
        "missing_in_bank": [],
    }


def test_multiple_transactions_sorted():
    bank = [
        {"transaction_id": "T3", "amount": 30},
        {"transaction_id": "T1", "amount": 10},
        {"transaction_id": "T2", "amount": 20},
    ]
    ledger = [
        {"transaction_id": "T2", "amount": 20},
        {"transaction_id": "T1", "amount": 10},
    ]
    result = reconcile_transactions(bank, ledger)
    assert result["matched"] == ["T1", "T2"]
    assert result["missing_in_ledger"] == ["T3"]


def test_inputs_not_mutated():
    bank = [{"transaction_id": "T1", "amount": 10}]
    ledger = [{"transaction_id": "T1", "amount": 10}]
    bank_copy = [item.copy() for item in bank]
    ledger_copy = [item.copy() for item in ledger]
    reconcile_transactions(bank, ledger)
    assert bank == bank_copy
    assert ledger == ledger_copy

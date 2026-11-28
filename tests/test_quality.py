import importlib.util
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "10-labs/data-quality/checks.py"
spec = importlib.util.spec_from_file_location("checks", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_valid():
    assert module.validate_records([{"id": 1, "amount": 0}]) == []


def test_duplicate_and_negative():
    errors = module.validate_records([{"id": 1, "amount": 5}, {"id": 1, "amount": -1}])
    assert len(errors) == 2


def test_missing_id_and_invalid_amount():
    assert len(module.validate_records([{"id": None, "amount": None}])) == 2

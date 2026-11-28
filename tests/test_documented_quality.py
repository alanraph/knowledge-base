import importlib.util
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "07-data-quality/quality-dimensions/checks.py"
spec = importlib.util.spec_from_file_location("quality_dimensions", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_checks():
    result = module.validate_orders([{"order_id": 1, "amount": 10}, {"order_id": 1, "amount": -2}, {"order_id": None, "amount": 3}])
    assert result == {"null_order_ids": 1, "duplicate_order_ids": 1, "negative_amounts": 1}

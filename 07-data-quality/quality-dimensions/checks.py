from collections import Counter

def validate_orders(rows):
    """Small pure-Python example; use distributed checks for large datasets."""
    ids = [r.get("order_id") for r in rows]
    return {
        "null_order_ids": sum(x is None for x in ids),
        "duplicate_order_ids": sum(n - 1 for n in Counter(x for x in ids if x is not None).values() if n > 1),
        "negative_amounts": sum(r.get("amount") is not None and r["amount"] < 0 for r in rows),
    }

if __name__ == "__main__":
    print(validate_orders([{"order_id": 1, "amount": 10}, {"order_id": 1, "amount": -5}]))

def validate_records(records):
    errors = []
    seen = set()
    for index, record in enumerate(records):
        key = record.get("id")
        amount = record.get("amount")
        if key is None:
            errors.append(f"row {index}: missing id")
        elif key in seen:
            errors.append(f"row {index}: duplicate id {key}")
        else:
            seen.add(key)
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount < 0:
            errors.append(f"row {index}: invalid amount")
    return errors


if __name__ == "__main__":
    batch = [{"id": 1, "amount": 10}, {"id": 1, "amount": -2}]
    print("Validation errors:", validate_records(batch))

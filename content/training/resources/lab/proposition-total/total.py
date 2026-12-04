def total_centimes(lines):
    total = sum(line["price_centimes"] * line["quantity"] for line in lines)
    if total < 0:
        raise ValueError("quantity must be non-negative")
    return total

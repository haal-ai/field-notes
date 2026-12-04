def total_centimes(lines):
    total = 0
    for line in lines:
        if line["quantity"] <= 0:
            raise ValueError("quantity must be non-negative")
        total += line["price_centimes"] * line["quantity"]
    return total

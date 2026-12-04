def total_centimes(lines):
    return sum(line["price_centimes"] * line["quantity"] for line in lines)

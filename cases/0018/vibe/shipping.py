def shipping_cost(weight):
    if weight < 0:
        raise ValueError("kaal ei saa olla negatiivne")
    base = 7.5
    return base if weight <= 5 else base + (weight - 5) * 1.2

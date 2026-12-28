def shipping_cost(weight):
    if weight <= 0:
        return 0.0
    base = 7.5
    return base if weight <= 5 else base + (weight - 5) * 1.2

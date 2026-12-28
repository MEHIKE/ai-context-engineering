def shipping_cost(weight):
    if weight <= 0:
        return 0.0
    if weight <= 5:
        return 7.5
    return 7.5 + (weight - 5) * 1.2

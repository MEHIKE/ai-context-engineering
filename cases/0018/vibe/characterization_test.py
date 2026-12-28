from shipping import shipping_cost

def test_negative_weight_is_free_today():
    assert shipping_cost(-1) == 0.0

def test_five_kg_flat_rate():
    assert shipping_cost(5) == 7.5

def test_seven_kg():
    assert shipping_cost(7) == 9.9

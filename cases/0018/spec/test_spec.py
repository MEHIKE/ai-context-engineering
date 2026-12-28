from shipping import shipping_cost

def test_r1_flat_rate_up_to_5():
    assert shipping_cost(0.5) == 7.5 and shipping_cost(5) == 7.5

def test_r2_above_5():
    assert shipping_cost(7) == 9.9

def test_r3_negative_stays_zero():
    assert shipping_cost(-1) == 0.0

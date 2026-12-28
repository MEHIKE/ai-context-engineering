from shipping import shipping_cost

def test_seven_kg():
    assert shipping_cost(7) == 9.9

def test_light_parcel():
    assert shipping_cost(2) == 7.5

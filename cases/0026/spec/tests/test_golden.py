import json
def vastus():
    return {"status": "ok", "n": 2}
def test_golden_matches():
    assert vastus() == json.load(open("tests/golden/orders.json"))

from search import search_by_name
def test_byName():
    orders = [{"id": 1, "name": "Mari Mets"}, {"id": 2, "name": "Jaan Tamm"}, {"id": 3, "name": "Mari Kask"}]
    assert [o["id"] for o in search_by_name(orders, "Mari")] == [1, 3]

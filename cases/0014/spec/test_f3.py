from search import paging
def test_paging():
    orders = [{"id": i} for i in range(1, 6)]
    assert [o["id"] for o in paging(orders, page=1, size=2)] == [1, 2]

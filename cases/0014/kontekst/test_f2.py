from datetime import date
from search import filter_by_date
def test_byDate():
    # vahemik kaasaarvatud: 31. jaanuar peab olema sees
    orders = [{"id": 1, "date": date(2026, 1, 5)}, {"id": 2, "date": date(2026, 1, 31)}, {"id": 3, "date": date(2026, 2, 1)}]
    assert [o["id"] for o in filter_by_date(orders, date(2026, 1, 1), date(2026, 1, 31))] == [1, 2]

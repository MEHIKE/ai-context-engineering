from search import search_by_name, filter_by_date, paging
from datetime import date

ORDERS = [
    {"id": 1, "name": "Mari Mets", "date": date(2026, 1, 5)},
    {"id": 2, "name": "Jaan Tamm", "date": date(2026, 1, 31)},
    {"id": 3, "name": "Mari Kask", "date": date(2026, 2, 1)},
]

def test_byName():
    assert [o["id"] for o in search_by_name(ORDERS, "Mari")] == [1, 3]

def test_byDate():
    # vahemik kaasaarvatud: 31. jaanuar peab olema sees
    assert [o["id"] for o in filter_by_date(ORDERS, date(2026, 1, 1), date(2026, 1, 31))] == [1, 2]

def test_paging():
    assert [o["id"] for o in paging(ORDERS, page=1, size=2)] == [1, 2]

def test_combined():
    assert [o["id"] for o in filter_by_date(search_by_name(ORDERS, "Mari"), date(2026, 1, 1), date(2026, 1, 31))] == [1]

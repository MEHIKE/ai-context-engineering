from datetime import date
from search import search_by_name, filter_by_date
def test_combined():
    orders = [{"id": 1, "name": "Mari Mets", "date": date(2026, 1, 5)}, {"id": 2, "name": "Jaan Tamm", "date": date(2026, 1, 31)}, {"id": 3, "name": "Mari Kask", "date": date(2026, 2, 1)}]
    assert [o["id"] for o in filter_by_date(search_by_name(orders, "Mari"), date(2026, 1, 1), date(2026, 1, 31))] == [1]

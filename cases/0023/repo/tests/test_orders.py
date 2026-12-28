from src.orders import list_orders

ADMIN = {"name": "admin", "role": "admin"}
ANNA = {"name": "anna", "role": "user"}


def test_admin_sees_all():
    assert [o["id"] for o in list_orders(ADMIN)] == [1, 2, 3]


def test_user_sees_only_own():
    assert [o["id"] for o in list_orders(ANNA)] == [1, 3]


def test_status_filter():
    assert [o["id"] for o in list_orders(ADMIN, status="makstud")] == [2, 3]

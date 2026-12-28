# Legacy näide (kursuse jaoks). Tellimuste loend, filtrid ja õigused.
ORDERS = [
    {"id": 1, "customer": "anna", "status": "uus", "total": 40},
    {"id": 2, "customer": "mari", "status": "makstud", "total": 75},
    {"id": 3, "customer": "anna", "status": "makstud", "total": 12},
]


def list_orders(user, status=None, customer=None):
    """Admin näeb kõiki tellimusi, kasutaja ainult enda omi."""
    rows = ORDERS
    if user["role"] != "admin":
        rows = [o for o in rows if o["customer"] == user["name"]]
    if status is not None:
        rows = [o for o in rows if o["status"] == status]
    if customer is not None:
        rows = [o for o in rows if o["customer"] == customer]
    return rows

def search_by_name(orders, q):
    return [o for o in orders if q.lower() in o["name"].lower()]

def filter_by_date(orders, start, end):
    return [o for o in orders if start <= o["date"] < end]

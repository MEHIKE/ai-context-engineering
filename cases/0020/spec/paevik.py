def search(entries, q):
    if not q.strip():
        return []
    ql = q.lower()
    hits = [e for e in entries if ql in e["text"].lower() and not e["deleted"]]
    return sorted(hits, key=lambda e: e["date"], reverse=True)

def search(entries, q):
    return [e for e in entries if q in e["text"]]

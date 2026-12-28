from paevik import search

ENTRIES = [
    {"date": "2026-01-02", "text": "Jooksin hommikul"},
    {"date": "2026-02-10", "text": "jooksin õhtul"},
    {"date": "2026-01-20", "text": "Puhkus"},
]

def test_r1_case_insensitive_and_newest_first():
    got = [e["date"] for e in search(ENTRIES, "jooksin")]
    assert got == ["2026-02-10", "2026-01-02"]

def test_r2_empty_query_returns_nothing():
    assert search(ENTRIES, "") == []

def test_r3_no_match_returns_empty_list():
    assert search(ENTRIES, "ujumine") == []

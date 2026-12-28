from paevik import search
def test_search_finds_word():
    entries = [{"date": "2026-01-02", "text": "Jooksin hommikul"}]
    assert len(search(entries, "Jooksin")) == 1

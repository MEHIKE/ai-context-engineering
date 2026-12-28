from paevik import search
from entries import ENTRIES

def test_r1_case_insensitive_newest_first():
    assert [e["date"] for e in search(ENTRIES, "JOOKSIN")] == ["2026-01-02"]

def test_r2_empty_query_empty_list():
    assert search(ENTRIES, "  ") == []

def test_r4_deleted_entries_excluded():
    # R4 [kinnitatud: ei, kustutatud kirjed ei kuulu otsingusse]
    assert all(not e["deleted"] for e in search(ENTRIES, "jooksin"))

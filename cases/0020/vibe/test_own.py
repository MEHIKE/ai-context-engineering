from paevik import search
from entries import ENTRIES
def test_finds():
    assert len(search(ENTRIES, "jooksin")) == 2

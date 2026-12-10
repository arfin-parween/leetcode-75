"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    assert play(mod.Trie,
                ["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
                [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]) == [None, None, True, False, True, None, True]

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.suggestedProducts(["mobile", "mouse", "moneypot", "monitor", "mousepad"], "mouse") == [
        ["mobile", "moneypot", "monitor"], ["mobile", "moneypot", "monitor"],
        ["mouse", "mousepad"], ["mouse", "mousepad"], ["mouse", "mousepad"]]


def test_example_2():
    s = mod.Solution()
    assert s.suggestedProducts(["havana"], "havana") == [["havana"]] * 6

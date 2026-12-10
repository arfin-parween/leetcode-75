"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    chars = list("aabbccc")
    assert s.compress(chars) == 6
    assert chars[:6] == list("a2b2c3")


def test_example_2():
    s = mod.Solution()
    chars = ["a"]
    assert s.compress(chars) == 1
    assert chars[:1] == ["a"]


def test_example_3():
    s = mod.Solution()
    chars = list("abbbbbbbbbbbb")
    assert s.compress(chars) == 4
    assert chars[:4] == list("ab12")

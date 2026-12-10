"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.decodeString("3[a]2[bc]") == "aaabcbc"


def test_example_2():
    s = mod.Solution()
    assert s.decodeString("3[a2[c]]") == "accaccacc"


def test_example_3():
    s = mod.Solution()
    assert s.decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"

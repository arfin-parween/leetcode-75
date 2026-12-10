"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.reverseWords("the sky is blue") == "blue is sky the"


def test_example_2():
    s = mod.Solution()
    assert s.reverseWords("  hello world  ") == "world hello"


def test_example_3():
    s = mod.Solution()
    assert s.reverseWords("a good   example") == "example good a"

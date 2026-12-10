"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.isSubsequence("abc", "ahbgdc") is True


def test_example_2():
    s = mod.Solution()
    assert s.isSubsequence("axc", "ahbgdc") is False

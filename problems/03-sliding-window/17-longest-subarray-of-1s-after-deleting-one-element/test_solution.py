"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.longestSubarray([1, 1, 0, 1]) == 3


def test_example_2():
    s = mod.Solution()
    assert s.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5


def test_example_3():
    s = mod.Solution()
    assert s.longestSubarray([1, 1, 1]) == 2

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1


def test_example_2():
    s = mod.Solution()
    assert s.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2


def test_example_3():
    s = mod.Solution()
    assert s.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0

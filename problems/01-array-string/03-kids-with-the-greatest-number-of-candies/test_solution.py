"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.kidsWithCandies([2, 3, 5, 1, 3], 3) == [True, True, True, False, True]


def test_example_2():
    s = mod.Solution()
    assert s.kidsWithCandies([4, 2, 1, 1, 2], 1) == [True, False, False, False, False]


def test_example_3():
    s = mod.Solution()
    assert s.kidsWithCandies([12, 1, 12], 10) == [True, False, True]

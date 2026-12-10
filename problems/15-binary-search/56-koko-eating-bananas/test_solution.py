"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4


def test_example_2():
    s = mod.Solution()
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30


def test_example_3():
    s = mod.Solution()
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23

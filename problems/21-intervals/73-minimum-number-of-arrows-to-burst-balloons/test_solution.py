"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2


def test_example_2():
    s = mod.Solution()
    assert s.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4


def test_example_3():
    s = mod.Solution()
    assert s.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2

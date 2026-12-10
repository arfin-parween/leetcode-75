"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_example_2():
    s = mod.Solution()
    assert s.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_example_3():
    s = mod.Solution()
    assert s.dailyTemperatures([30, 60, 90]) == [1, 1, 0]

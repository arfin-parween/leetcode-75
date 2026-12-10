"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.totalCost([17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4) == 11


def test_example_2():
    s = mod.Solution()
    assert s.totalCost([1, 2, 4, 1], 3, 3) == 4

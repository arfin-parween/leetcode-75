"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.maxScore([1, 3, 3, 2], [2, 1, 3, 4], 3) == 12


def test_example_2():
    s = mod.Solution()
    assert s.maxScore([4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1) == 30

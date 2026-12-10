"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.pivotIndex([1, 7, 3, 6, 5, 6]) == 3


def test_example_2():
    s = mod.Solution()
    assert s.pivotIndex([1, 2, 3]) == -1


def test_example_3():
    s = mod.Solution()
    assert s.pivotIndex([2, 1, -1]) == 0

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.equalPairs([[3, 2, 1], [1, 7, 6], [2, 7, 7]]) == 1


def test_example_2():
    s = mod.Solution()
    assert s.equalPairs([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]) == 3

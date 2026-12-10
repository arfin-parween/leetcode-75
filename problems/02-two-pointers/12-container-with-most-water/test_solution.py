"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_example_2():
    s = mod.Solution()
    assert s.maxArea([1, 1]) == 1

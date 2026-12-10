"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.findMaxAverage([1, 12, -5, -6, 50, 3], 4) == approx(12.75)


def test_example_2():
    s = mod.Solution()
    assert s.findMaxAverage([5], 1) == approx(5.0)

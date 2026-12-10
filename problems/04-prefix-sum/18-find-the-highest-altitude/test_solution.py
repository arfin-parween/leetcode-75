"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.largestAltitude([-5, 1, 5, 0, -7]) == 1


def test_example_2():
    s = mod.Solution()
    assert s.largestAltitude([-4, -3, -2, -1, 4, 3, 2]) == 0

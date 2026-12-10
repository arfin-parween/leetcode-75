"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.minDistance("horse", "ros") == 3


def test_example_2():
    s = mod.Solution()
    assert s.minDistance("intention", "execution") == 5

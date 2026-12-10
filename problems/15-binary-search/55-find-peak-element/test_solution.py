"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.findPeakElement([1, 2, 3, 1]) == 2


def test_example_2():
    s = mod.Solution()
    # either peak is accepted
    assert s.findPeakElement([1, 2, 1, 3, 5, 6, 4]) in (1, 5)

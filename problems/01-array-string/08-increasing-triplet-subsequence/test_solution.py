"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.increasingTriplet([1, 2, 3, 4, 5]) is True


def test_example_2():
    s = mod.Solution()
    assert s.increasingTriplet([5, 4, 3, 2, 1]) is False


def test_example_3():
    s = mod.Solution()
    assert s.increasingTriplet([2, 1, 5, 0, 4, 6]) is True

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.uniqueOccurrences([1, 2, 2, 1, 1, 3]) is True


def test_example_2():
    s = mod.Solution()
    assert s.uniqueOccurrences([1, 2]) is False


def test_example_3():
    s = mod.Solution()
    assert s.uniqueOccurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]) is True

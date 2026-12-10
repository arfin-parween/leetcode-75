"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert [sorted(x) for x in s.findDifference([1, 2, 3], [2, 4, 6])] == [[1, 3], [4, 6]]


def test_example_2():
    s = mod.Solution()
    assert [sorted(x) for x in s.findDifference([1, 2, 3, 3], [1, 1, 2, 2])] == [[3], []]

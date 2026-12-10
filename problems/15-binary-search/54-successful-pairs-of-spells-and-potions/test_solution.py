"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.successfulPairs([5, 1, 3], [1, 2, 3, 4, 5], 7) == [4, 0, 3]


def test_example_2():
    s = mod.Solution()
    assert s.successfulPairs([3, 1, 2], [8, 5, 8], 16) == [2, 0, 2]

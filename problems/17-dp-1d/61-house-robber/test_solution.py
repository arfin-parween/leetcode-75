"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.rob([1, 2, 3, 1]) == 4


def test_example_2():
    s = mod.Solution()
    assert s.rob([2, 7, 9, 3, 1]) == 12

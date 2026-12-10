"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.maxLevelSum(make_tree([1, 7, 0, 7, -8, None, None])) == 2


def test_example_2():
    s = mod.Solution()
    assert s.maxLevelSum(make_tree([989, None, 10250, 98693, -89388, None, None, None, -32127])) == 2

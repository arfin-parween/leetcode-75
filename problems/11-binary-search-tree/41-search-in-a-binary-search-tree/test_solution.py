"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert tree_values(s.searchBST(make_tree([4, 2, 7, 1, 3]), 2)) == [2, 1, 3]


def test_example_2():
    s = mod.Solution()
    assert s.searchBST(make_tree([4, 2, 7, 1, 3]), 5) is None

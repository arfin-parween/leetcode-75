"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert s.lowestCommonAncestor(root, find(root, 5), find(root, 1)).val == 3


def test_example_2():
    s = mod.Solution()
    root = make_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    assert s.lowestCommonAncestor(root, find(root, 5), find(root, 4)).val == 5


def test_example_3():
    s = mod.Solution()
    root = make_tree([1, 2])
    assert s.lowestCommonAncestor(root, find(root, 1), find(root, 2)).val == 1

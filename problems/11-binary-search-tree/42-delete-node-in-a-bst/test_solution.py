"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    # several shapes are valid, so check the in-order walk: still sorted, key gone
    assert inorder(s.deleteNode(make_tree([5, 3, 6, 2, 4, None, 7]), 3)) == [2, 4, 5, 6, 7]


def test_example_2():
    s = mod.Solution()
    assert tree_values(s.deleteNode(make_tree([5, 3, 6, 2, 4, None, 7]), 0)) == [5, 3, 6, 2, 4, None, 7]


def test_example_3():
    s = mod.Solution()
    assert s.deleteNode(make_tree([]), 0) is None

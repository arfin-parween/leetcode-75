"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.rightSideView(make_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]


def test_example_2():
    s = mod.Solution()
    assert s.rightSideView(make_tree([1, None, 3])) == [1, 3]


def test_example_3():
    s = mod.Solution()
    assert s.rightSideView(make_tree([])) == []

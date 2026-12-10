"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.goodNodes(make_tree([3, 1, 4, 3, None, 1, 5])) == 4


def test_example_2():
    s = mod.Solution()
    assert s.goodNodes(make_tree([3, 3, None, 4, 2])) == 3


def test_example_3():
    s = mod.Solution()
    assert s.goodNodes(make_tree([1])) == 1

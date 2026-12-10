"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.maxDepth(make_tree([3, 9, 20, None, None, 15, 7])) == 3


def test_example_2():
    s = mod.Solution()
    assert s.maxDepth(make_tree([1, None, 2])) == 2

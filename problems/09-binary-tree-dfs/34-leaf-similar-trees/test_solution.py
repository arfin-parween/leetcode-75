"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.leafSimilar(make_tree([3, 5, 1, 6, 2, 9, 8, None, None, 7, 4]),
                         make_tree([3, 5, 1, 6, 7, 4, 2, None, None, None, None, None, None, 9, 8])) is True


def test_example_2():
    s = mod.Solution()
    assert s.leafSimilar(make_tree([1, 2, 3]), make_tree([1, 3, 2])) is False

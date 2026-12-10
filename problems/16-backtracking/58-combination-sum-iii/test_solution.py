"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert sorted(sorted(c) for c in s.combinationSum3(3, 7)) == [[1, 2, 4]]


def test_example_2():
    s = mod.Solution()
    assert sorted(sorted(c) for c in s.combinationSum3(3, 9)) == [[1, 2, 6], [1, 3, 5], [2, 3, 4]]


def test_example_3():
    s = mod.Solution()
    assert s.combinationSum3(4, 1) == []

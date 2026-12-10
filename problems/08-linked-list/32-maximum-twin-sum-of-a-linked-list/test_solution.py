"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.pairSum(make_list([5, 4, 2, 1])) == 6


def test_example_2():
    s = mod.Solution()
    assert s.pairSum(make_list([4, 2, 2, 3])) == 7


def test_example_3():
    s = mod.Solution()
    assert s.pairSum(make_list([1, 100000])) == 100001

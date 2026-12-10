"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert list_values(s.reverseList(make_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]


def test_example_2():
    s = mod.Solution()
    assert list_values(s.reverseList(make_list([1, 2]))) == [2, 1]


def test_example_3():
    s = mod.Solution()
    assert list_values(s.reverseList(make_list([]))) == []

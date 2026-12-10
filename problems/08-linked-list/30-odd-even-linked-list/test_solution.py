"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert list_values(s.oddEvenList(make_list([1, 2, 3, 4, 5]))) == [1, 3, 5, 2, 4]


def test_example_2():
    s = mod.Solution()
    assert list_values(s.oddEvenList(make_list([2, 1, 3, 5, 6, 4, 7]))) == [2, 3, 6, 7, 1, 5, 4]

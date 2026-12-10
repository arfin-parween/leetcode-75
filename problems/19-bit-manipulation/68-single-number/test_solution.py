"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.singleNumber([2, 2, 1]) == 1


def test_example_2():
    s = mod.Solution()
    assert s.singleNumber([4, 1, 2, 1, 2]) == 4


def test_example_3():
    s = mod.Solution()
    assert s.singleNumber([1]) == 1

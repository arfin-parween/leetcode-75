"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.minReorder(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]) == 3


def test_example_2():
    s = mod.Solution()
    assert s.minReorder(5, [[1, 0], [1, 2], [3, 2], [3, 4]]) == 2


def test_example_3():
    s = mod.Solution()
    assert s.minReorder(3, [[1, 0], [2, 0]]) == 0

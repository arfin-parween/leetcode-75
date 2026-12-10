"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.calcEquation([["a", "b"], ["b", "c"]], [2.0, 3.0],
                          [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]) == approx([6.0, 0.5, -1.0, 1.0, -1.0])


def test_example_2():
    s = mod.Solution()
    assert s.calcEquation([["a", "b"], ["b", "c"], ["bc", "cd"]], [1.5, 2.5, 5.0],
                          [["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]]) == approx([3.75, 0.4, 5.0, 0.2])

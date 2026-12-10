"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.asteroidCollision([5, 10, -5]) == [5, 10]


def test_example_2():
    s = mod.Solution()
    assert s.asteroidCollision([8, -8]) == []


def test_example_3():
    s = mod.Solution()
    assert s.asteroidCollision([10, 2, -5]) == [10]

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    mod.guess = make_guess(6)
    assert s.guessNumber(10) == 6


def test_example_2():
    s = mod.Solution()
    mod.guess = make_guess(1)
    assert s.guessNumber(1) == 1


def test_example_3():
    s = mod.Solution()
    mod.guess = make_guess(1)
    assert s.guessNumber(2) == 1

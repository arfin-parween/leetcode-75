"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    assert play(mod.StockSpanner,
                ["StockSpanner", "next", "next", "next", "next", "next", "next", "next"],
                [[], [100], [80], [60], [70], [60], [75], [85]]) == [None, 1, 1, 1, 2, 1, 4, 6]

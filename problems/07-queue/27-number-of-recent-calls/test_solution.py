"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    assert play(mod.RecentCounter, ["RecentCounter", "ping", "ping", "ping", "ping"],
                [[], [1], [100], [3001], [3002]]) == [None, 1, 2, 3, 3]

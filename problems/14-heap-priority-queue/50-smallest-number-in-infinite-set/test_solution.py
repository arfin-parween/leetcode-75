"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    assert play(mod.SmallestInfiniteSet,
                ["SmallestInfiniteSet", "addBack", "popSmallest", "popSmallest", "popSmallest",
                 "addBack", "popSmallest", "popSmallest", "popSmallest"],
                [[], [2], [], [], [], [1], [], [], []]) == [None, None, 1, 2, 3, None, 1, 4, 5]

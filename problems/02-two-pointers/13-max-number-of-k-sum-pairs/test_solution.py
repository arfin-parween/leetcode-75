"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.maxOperations([1, 2, 3, 4], 5) == 2


def test_example_2():
    s = mod.Solution()
    assert s.maxOperations([3, 1, 3, 4, 3], 6) == 1

"""Examples from the problem statement. Add your own edge cases below."""
from lc75.testing import *  # noqa: F401,F403

mod = load(__file__)


def test_example_1():
    s = mod.Solution()
    assert s.mergeAlternately("abc", "pqr") == "apbqcr"


def test_example_2():
    s = mod.Solution()
    assert s.mergeAlternately("ab", "pqrs") == "apbqrs"


def test_example_3():
    s = mod.Solution()
    assert s.mergeAlternately("abcd", "pq") == "apbqcd"

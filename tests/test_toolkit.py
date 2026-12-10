"""Checks for the repo's own tooling: catalog, headers, helpers."""
from pathlib import Path

from lc75.catalog import CATEGORIES, PROBLEMS
from lc75.meta import read_meta
from lc75.testing import make_guess, play
from lc75.structures import find, inorder, list_values, make_list, make_tree, tree_values

ROOT = Path(__file__).resolve().parent.parent


def test_catalog_is_the_full_study_plan():
    assert len(PROBLEMS) == 75
    assert len(CATEGORIES) == 22
    assert [p[0] for p in PROBLEMS] == list(range(1, 76))
    assert len({p[1] for p in PROBLEMS}) == 75


def test_every_problem_folder_is_complete_and_parses():
    for *_, folder in PROBLEMS:
        for name in ("solution.py", "test_solution.py", "README.md"):
            assert (ROOT / folder / name).is_file(), f"{folder}/{name} missing"
        read_meta(ROOT / folder / "solution.py")


def test_linked_list_round_trip():
    assert list_values(make_list([1, 2, 3])) == [1, 2, 3]
    assert make_list([]) is None


def test_tree_round_trip():
    values = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
    root = make_tree(values)
    assert tree_values(root) == values
    assert inorder(root) == [6, 5, 7, 2, 4, 3, 0, 1, 8]
    assert find(root, 7).val == 7 and find(root, 42) is None
    assert make_tree([]) is None


def test_play_and_guess():
    class Counter:
        def __init__(self):
            self.n = 0

        def add(self, k):
            self.n += k
            return self.n

    assert play(Counter, ["Counter", "add", "add"], [[], [2], [3]]) == [None, 2, 5]
    guess = make_guess(6)
    assert (guess(5), guess(6), guess(7)) == (1, 0, -1)

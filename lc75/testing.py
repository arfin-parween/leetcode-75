"""Helpers used by every problems/**/test_solution.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType
from typing import Any, Callable, List

import pytest
from pytest import approx

from .meta import read_meta
from .structures import (ListNode, TreeNode, find, inorder, list_values,
                         make_list, make_tree, tree_values)

__all__ = [
    "load", "play", "make_guess", "approx",
    "ListNode", "TreeNode", "make_list", "list_values",
    "make_tree", "tree_values", "find", "inorder",
]


def load(test_file: str) -> ModuleType:
    """Import the solution.py next to `test_file`.

    Problems still marked `Status: todo` are skipped, so CI stays green
    while you work through the list.
    """
    folder = Path(test_file).resolve().parent
    source = folder / "solution.py"
    if read_meta(source)["status"] == "todo":
        pytest.skip("not solved yet (Status: todo)", allow_module_level=True)
    name = "lc75_" + folder.name.replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def play(cls: type, ops: List[str], args: List[List[Any]]) -> List[Any]:
    """Run a design problem in LeetCode's format.

    play(Trie, ["Trie", "insert", "search"], [[], ["a"], ["a"]]) -> [None, None, True]
    """
    obj = cls(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


def make_guess(pick: int) -> Callable[[int], int]:
    """The `guess` API for 374. Guess Number Higher or Lower."""
    def guess(num: int) -> int:
        return 0 if num == pick else (-1 if num > pick else 1)
    return guess

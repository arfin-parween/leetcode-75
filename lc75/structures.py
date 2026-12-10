"""LeetCode's ListNode / TreeNode, plus converters to and from plain lists."""
from __future__ import annotations

from collections import deque
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({list_values(self)})"


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None,
                 right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({tree_values(self)})"


# ── linked lists ────────────────────────────────────────────────────────────
def make_list(values: List[int]) -> Optional[ListNode]:
    """[1, 2, 3] -> 1 -> 2 -> 3"""
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def list_values(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# ── binary trees (LeetCode level-order format) ──────────────────────────────
def make_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """[3, 9, 20, None, None, 15, 7] -> TreeNode, exactly like LeetCode."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def tree_values(root: Optional[TreeNode]) -> List[Optional[int]]:
    """TreeNode -> LeetCode level-order list, trailing Nones trimmed."""
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.extend((node.left, node.right))
    while out and out[-1] is None:
        out.pop()
    return out


def find(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    """First node holding `val` (pre-order)."""
    if root is None or root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)


def inorder(root: Optional[TreeNode]) -> List[int]:
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []

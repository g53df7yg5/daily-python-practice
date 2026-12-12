"""Day 12: binary tree traversal (preorder, inorder, postorder, level order)."""

from collections import deque
from dataclasses import dataclass


@dataclass
class TreeNode:
    value: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


def preorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def inorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def postorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    result: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        result.append([node.value for node in level])
        for node in level:
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return result


def main() -> None:
    #       4
    #      / \
    #     2   6
    #    / \   \
    #   1   3   7
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, None, TreeNode(7)))

    assert preorder(root) == [4, 2, 1, 3, 6, 7]
    assert inorder(root) == [1, 2, 3, 4, 6, 7]
    assert postorder(root) == [1, 3, 2, 7, 6, 4]
    assert level_order(root) == [[4], [2, 6], [1, 3, 7]]
    assert preorder(None) == [] and level_order(None) == []
    assert inorder(TreeNode(5)) == [5]

    print("preorder:   ", preorder(root))
    print("inorder:    ", inorder(root))
    print("postorder:  ", postorder(root))
    print("level order:", level_order(root))
    print("All tests passed.")


if __name__ == "__main__":
    main()

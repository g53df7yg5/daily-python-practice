# Day 12: Binary Tree Traversal

Implement the four classic binary tree traversals:

- **Preorder**: root, left subtree, right subtree.
- **Inorder**: left subtree, root, right subtree (yields sorted order for a BST).
- **Postorder**: left subtree, right subtree, root.
- **Level order**: breadth-first, one list per depth, using a queue (`collections.deque`).

The first three are recursive; level order is iterative with a queue, taking a
snapshot of the queue size at each depth so nodes group by level.

## Run

```bash
python3 day-12/binary_tree_traversal.py
```

The script runs a few `assert` self-tests before printing the traversals.

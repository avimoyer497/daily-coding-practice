# Day 16: Binary Tree Traversal

Visit every node of a binary tree in preorder, inorder and
postorder.

## Idea

Each traversal recurses into the left and right subtrees; only
the position of the root differs. Preorder is root-left-right,
inorder is left-root-right, and postorder is left-right-root.
For a binary search tree, inorder yields the values in sorted
order. All three are O(n) time with O(h) recursion-stack space
for a tree of height h.

## Run

```bash
python3 day-16/binary_tree_traversal.py
```

Expected output: `All asserts passed.` plus the three traversal
orders for the example tree.

## Files

- `binary_tree_traversal.py` — `TreeNode`, `preorder`, `inorder`
  and `postorder`, with asserts for a balanced tree, the empty
  tree, a single node, and a skewed tree.

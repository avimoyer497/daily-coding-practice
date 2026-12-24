"""Day 16: Binary Tree Traversal.

Visit every node of a binary tree in three classic orders:
preorder (root, left, right), inorder (left, root, right) and
postorder (left, right, root). Each traversal is O(n) time;
the recursion stack adds O(h) space for a tree of height h.
For a binary search tree, inorder yields values in sorted order.

Run: python3 day-16/binary_tree_traversal.py
"""


class TreeNode:
    """One node of a binary tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(root):
    """Return values in root-left-right order."""
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def inorder(root):
    """Return values in left-root-right order."""
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def postorder(root):
    """Return values in left-right-root order."""
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


if __name__ == "__main__":
    #        4
    #      /   \
    #     2     6
    #    / \   / \
    #   1   3 5   7
    tree = TreeNode(
        4,
        TreeNode(2, TreeNode(1), TreeNode(3)),
        TreeNode(6, TreeNode(5), TreeNode(7)),
    )
    assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
    assert preorder(None) == inorder(None) == postorder(None) == []
    single = TreeNode(42)
    assert preorder(single) == inorder(single) == postorder(single) == [42]
    # A skewed tree: only right children.
    skewed = TreeNode(1, right=TreeNode(2, right=TreeNode(3)))
    assert preorder(skewed) == [1, 2, 3]
    assert inorder(skewed) == [1, 2, 3]
    assert postorder(skewed) == [3, 2, 1]
    print("All asserts passed.")
    print(f"preorder  = {preorder(tree)}")
    print(f"inorder   = {inorder(tree)}")
    print(f"postorder = {postorder(tree)}")

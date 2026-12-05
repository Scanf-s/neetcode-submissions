# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def recursion(self, node: Optional[TreeNode]) -> None:
        if not node:
            return

        temp: Optional[TreeNode] = node.left
        node.left = node.right
        node.right = temp
        self.recursion(node.left)
        self.recursion(node.right)

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return root

        self.recursion(root)
        return root
        
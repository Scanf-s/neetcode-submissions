# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def recursion(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0

        left = self.recursion(node.left)
        if left == -1:
            return -1

        right = self.recursion(node.right)
        if right == -1:
            return -1

        if abs(left - right) > 1:
            return -1

        return 1 + max(left, right)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.recursion(root) != -1
        
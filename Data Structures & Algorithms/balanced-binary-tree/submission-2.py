# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
          1
        2   2
     3         3
   4             4 
"""
class Solution:

    def recursion(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0

        left: int = self.recursion(node.left)
        right: int = self.recursion(node.right)
        if left == -1 or right == -1:
            return -1
        
        if abs(left - right) <= 1:
            return 1 + max(left, right)
            
        return -1

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        left: int = self.recursion(root.left)
        right: int = self.recursion(root.right)
        if left == -1 or right == -1:
            return False
        return True if abs(left - right) <= 1 else False
        
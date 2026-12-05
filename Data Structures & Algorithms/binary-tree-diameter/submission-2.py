# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self) -> None:
        self.best: int = 0
        
    def recursion(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        
        left = self.recursion(node.left)
        right = self.recursion(node.right)
        self.best = max(self.best, left + right)
        return 1 + max(left, right)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        self.recursion(root)
        return self.best

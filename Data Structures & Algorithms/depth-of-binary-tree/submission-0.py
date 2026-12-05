# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def recursion(self, node: Optional[TreeNode], depth: int) -> int:
        if not node:
            return depth
        
        return max(self.recursion(node.left, depth + 1), self.recursion(node.right, depth + 1))

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth: int = 0
        return self.recursion(root, depth)

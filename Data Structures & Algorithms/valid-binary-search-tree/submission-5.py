# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def recursion(
        self,
        node: Optional[TreeNode],
        lower: float,
        upper: float
    ) -> bool:
        if not node:
            return True

        if not lower < node.val < upper:
            return False

        return (
            self.recursion(node.left, lower, node.val)
            and
            self.recursion(node.right, node.val, upper)
        )

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.recursion(root, float('-inf'), float('inf'))

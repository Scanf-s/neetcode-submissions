# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def traverse(self, node: TreeNode, target: TreeNode, traverse_result: list[int]) -> None:
        if not node:
            return

        traverse_result.append(node)
        if node.val == target.val:
            return
        elif node.val > target.val:
            self.traverse(node.left, target, traverse_result)
        else:
            self.traverse(node.right, target, traverse_result)

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_traverse: list[TreeNode] = []
        q_traverse: list[TreeNode] = []
        self.traverse(root, p, p_traverse)
        self.traverse(root, q, q_traverse)

        result: TreeNode = root
        for a, b, in zip(p_traverse, q_traverse):
            if a.val != b.val:
                break
            result = a
        return result

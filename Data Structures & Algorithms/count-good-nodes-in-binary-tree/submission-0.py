# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        
        good_nodes: int = 0
        q: deque = deque()
        q.append((root, root.val))
        while q:
            cur, max_val = q.popleft()
            if cur.val >= max_val:
                good_nodes += 1
            
            if cur.left:
                q.append((cur.left, max(cur.val, max_val)))
            if cur.right:
                q.append((cur.right, max(cur.val, max_val)))
        return good_nodes

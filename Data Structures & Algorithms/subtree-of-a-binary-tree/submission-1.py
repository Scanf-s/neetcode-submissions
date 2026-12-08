# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def recursion(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True

        if (p and not q) or (not p and q):
            return False

        if p and q and p.val != q.val:
            return False
        
        left: bool = self.recursion(p.left, q.left)
        if not left:
            return False
        right: bool = self.recursion(p.right, q.right)
        if not right:
            return False

        return True

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root or not subRoot:
            return False
        
        target: list[TreeNode] = []
        q: deque = deque()
        q.append(root)
        while q:
            cur: TreeNode = q.popleft()
            if cur.val == subRoot.val:
                target.append(cur)
            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)
    
        if not target:
            return False
        
        for node in target:
            if self.recursion(node, subRoot):
                return True
        return False

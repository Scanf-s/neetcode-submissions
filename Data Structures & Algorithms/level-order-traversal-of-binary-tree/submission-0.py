# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q: deque = deque()
        q.append((root, 1))
        result: list[list[int]] = [[root.val]]
        while q:
            cur, cur_lvl = q.popleft()
            if len(result) <= cur_lvl:
                result.append([])
            
            if cur.left:
                result[cur_lvl].append(cur.left.val)
                q.append((cur.left, cur_lvl + 1))
            if cur.right:
                result[cur_lvl].append(cur.right.val)
                q.append((cur.right, cur_lvl + 1))
            
        return result[:-1]

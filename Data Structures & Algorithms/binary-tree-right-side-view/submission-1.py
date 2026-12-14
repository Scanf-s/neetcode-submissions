# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        q: deque = deque()
        by_level: dict[int, TreeNode] = {}
        q.append((root, 1))
        while q:
            cur, cur_lvl = q.popleft()
            by_level[cur_lvl] = cur
            if cur.left:
                q.append((cur.left, cur_lvl + 1))
            if cur.right:
                q.append((cur.right, cur_lvl + 1))

        result: list[int] = []
        for node in by_level.values():
            result.append(node.val)
        return result

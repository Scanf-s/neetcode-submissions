# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque, defaultdict
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        q: deque = deque()
        by_level: dict[int, list[TreeNode]] = defaultdict(list)
        q.append((root, 1))
        by_level[1].append(root)
        while q:
            cur, cur_lvl = q.popleft()
            by_level[cur_lvl].append(cur)
            if cur.left:
                q.append((cur.left, cur_lvl + 1))
            if cur.right:
                q.append((cur.right, cur_lvl + 1))

        result: list[int] = []
        for item in by_level.values():
            result.append(item[-1].val)
        return result

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
import heapq
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        heap: list = []
        if not root:
            return -1

        q: deque = deque()
        q.append(root)
        while q:
            cur: TreeNode = q.popleft()
            heapq.heappush(heap, -cur.val)
            if len(heap) > k:
                heapq.heappop(heap)

            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)

        return -heap[0]

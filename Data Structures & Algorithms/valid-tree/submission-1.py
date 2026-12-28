from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        queue = deque([0])
        seen = {0}

        while queue:
            cur = queue.popleft()

            for next_node in graph[cur]:
                if next_node not in seen:
                    seen.add(next_node)
                    queue.append(next_node)

        return len(seen) == n
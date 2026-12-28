class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        seen = set()

        def dfs(cur: int, parent: int) -> bool:
            if cur in seen:
                return False

            seen.add(cur)

            for next_node in graph[cur]:
                if next_node == parent:
                    continue

                if not dfs(next_node, cur):
                    return False

            return True

        return dfs(0, -1) and len(seen) == n

from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m: int = len(heights)
        n: int = len(heights[0])
        result: list[list[int]] = []
        p_visited: list[list[bool]] = [[False for _ in range(n)] for _ in range(m)]
        p_queue: deque = deque()
        a_visited: list[list[bool]] = [[False for _ in range(n)] for _ in range(m)]
        a_queue: deque = deque()

        for i in range(m):
            p_queue.append((i, 0))
            p_visited[i][0] = True
        for i in range(1, n):
            p_queue.append((0, i))
            p_visited[0][i] = True

        for i in range(m):
            a_queue.append((i, n - 1))
            a_visited[i][n - 1] = True
        for i in range(n):
            a_queue.append((m - 1, i))
            a_visited[m - 1][i] = True

        while p_queue:
            cx, cy = p_queue.popleft()
            for dx, dy in [(-1, 0), (0, 1), (0, -1), (1, 0)]:
                nx, ny = cx + dx, cy + dy
                if (
                    0 <= nx < m and
                    0 <= ny < n and
                    not p_visited[nx][ny] and
                    heights[nx][ny] >= heights[cx][cy]
                ):
                    p_visited[nx][ny] = True
                    p_queue.append((nx, ny))
        
        while a_queue:
            cx, cy = a_queue.popleft()
            for dx, dy in [(-1, 0), (0, 1), (0, -1), (1, 0)]:
                nx, ny = cx + dx, cy + dy
                if (
                    0 <= nx < m and
                    0 <= ny < n and
                    not a_visited[nx][ny] and
                    heights[nx][ny] >= heights[cx][cy]
                ):
                    a_visited[nx][ny] = True
                    a_queue.append((nx, ny))

        for i in range(m):
            for j in range(n):
                if p_visited[i][j] and a_visited[i][j]:
                    result.append([i, j])
        return result
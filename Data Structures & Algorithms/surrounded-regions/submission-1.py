from collections import deque
class Solution:

    def bfs(self, i: int, j: int, m: int, n: int, visited: list[list[bool]], board: list[list[int]]) -> None:
        q: deque = deque()
        q.append((i, j))
        visited[i][j] = True
        track: list[tuple[int, int]] = [(i, j)]
        while q:
            cx, cy = q.popleft()
            for dx, dy in [(-1, 0), (0, 1), (0, -1), (1, 0)]:
                nx, ny = cx + dx, cy + dy
                if (
                    0 <= nx < m and
                    0 <= ny < n and
                    not visited[nx][ny] and
                    board[nx][ny] == 'O'
                ):
                    visited[nx][ny] = True
                    q.append((nx, ny))
                    track.append((nx, ny))

        for i, j in track:
            if (
                i == 0 or
                i == m - 1 or
                j == 0 or
                j == n - 1
            ):
                return
                    
        for i, j in track:
            board[i][j] = 'X'

        return

    def solve(self, board: List[List[str]]) -> None:
        m: int = len(board)
        n: int = len(board[0])
        visited: list[list[bool]] = [[False for _ in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if (
                    board[i][j] == 'O' and 
                    not visited[i][j]
                ):
                    self.bfs(i, j, m, n, visited, board)
        return

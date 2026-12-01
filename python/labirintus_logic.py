import random

class Labirintus:
    def __init__(self, size=15):
        self.size = size if size % 2 == 1 else size + 1
        self.grid = [[1] * self.size for _ in range(self.size)]
        self.start = (1, 1)
        self.end = (self.size - 2, self.size - 2)

    def generate_puzzle(self):
        self.grid = [[1] * self.size for _ in range(self.size)]
        visited = set()

        def dfs(r, c):
            self.grid[r][c] = 0
            visited.add((r, c))
            dirs = [(0, 2), (0, -2), (2, 0), (-2, 0)]
            random.shuffle(dirs)
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 < nr < self.size - 1 and 0 < nc < self.size - 1 and (nr, nc) not in visited:
                    self.grid[r + dr // 2][c + dc // 2] = 0
                    dfs(nr, nc)

        dfs(*self.start)
        self.grid[self.end[0]][self.end[1]] = 0

    def solve(self, start=None):
        origin = self.start if start is None else start
        queue = [(origin, [origin])]
        visited = {origin}
        while queue:
            (r, c), path = queue.pop(0)
            if (r, c) == self.end:
                return path
            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size and self.grid[nr][nc] == 0 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + [(nr, nc)]))
        return []

import random
import itertools

class Lampa:
    def __init__(self, size=5):
        self.size = size
        self.board = [[0] * self.size for _ in range(self.size)]

    def toggle(self, r, c, board=None):
        b = self.board if board is None else board
        for dr, dc in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                b[nr][nc] ^= 1

    def generate_puzzle(self, clicks=10):
        self.board = [[0] * self.size for _ in range(self.size)]
        for _ in range(clicks):
            self.toggle(random.randrange(self.size), random.randrange(self.size))

    def is_solved(self):
        return all(v == 0 for row in self.board for v in row)

    def solve(self):
        for first_row in itertools.product((0, 1), repeat=self.size):
            temp = [row[:] for row in self.board]
            clicks = []

            for c, click in enumerate(first_row):
                if click:
                    self.toggle(0, c, temp)
                    clicks.append((0, c))

            for r in range(1, self.size):
                for c in range(self.size):
                    if temp[r - 1][c]:
                        self.toggle(r, c, temp)
                        clicks.append((r, c))

            if all(v == 0 for v in temp[-1]):
                return clicks
        return []

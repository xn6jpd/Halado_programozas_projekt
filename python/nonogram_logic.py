import random

class Nonogram:
    def __init__(self, size=5):
        self.size = size
        self.row_clues = []
        self.col_clues = []
        self.solution_board = []

    def _get_clues(self, line):
        clues, count = [], 0
        for cell in line:
            if cell:
                count += 1
            elif count:
                clues.append(count)
                count = 0
        if count:
            clues.append(count)
        return clues or [0]

    def generate_puzzle(self):
        self.solution_board = [[random.choice((0, 0, 1)) for _ in range(self.size)] for _ in range(self.size)]
        self.row_clues = [self._get_clues(row) for row in self.solution_board]
        self.col_clues = [self._get_clues([self.solution_board[r][c] for r in range(self.size)]) for c in range(self.size)]

    def solve(self):
        return [row[:] for row in self.solution_board]

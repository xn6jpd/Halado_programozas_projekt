import random

class Kakuro:
    def __init__(self, size=5):
        self.size = size
        self.board = [[0] * self.size for _ in range(self.size)]
        self.row_clues = [0] * self.size
        self.col_clues = [0] * self.size
        self.solution_board = []

    def _fill(self, r, c):
        if r == self.size:
            return True
        next_r, next_c = (r + 1, 1) if c == self.size - 1 else (r, c + 1)

        nums = list(range(1, 10))
        random.shuffle(nums)

        for num in nums:
            if num not in self.board[r] and all(self.board[i][c] != num for i in range(self.size)):
                self.board[r][c] = num
                if self._fill(next_r, next_c):
                    return True
                self.board[r][c] = 0
        return False

    def generate_puzzle(self):
        self.board = [[0] * self.size for _ in range(self.size)]
        self._fill(1, 1)

        for r in range(1, self.size):
            self.row_clues[r] = sum(self.board[r][1:])
        for c in range(1, self.size):
            self.col_clues[c] = sum(self.board[i][c] for i in range(1, self.size))

        self.solution_board = [row[:] for row in self.board]
        self.board = [[0] * self.size for _ in range(self.size)]

    def solve(self):
        if self.solution_board:
            self.board = [row[:] for row in self.solution_board]
            return True
        return False

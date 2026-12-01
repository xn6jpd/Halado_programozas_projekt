import random

class NQueens:
    def __init__(self, size=8):
        self.size = size
        self.board = [[0] * self.size for _ in range(self.size)]
        self.fixed_queens = []

    def is_safe(self, board, row, col):
        for r in range(self.size):
            for c in range(self.size):
                if board[r][c] and (r, c) != (row, col):
                    if r == row or c == col or abs(r - row) == abs(c - col):
                        return False
        return True

    def _solve(self, board, col):
        if col == self.size:
            return True
        if any(board[r][col] for r in range(self.size)):
            return self._solve(board, col + 1)

        for r in range(self.size):
            if self.is_safe(board, r, col):
                board[r][col] = 1
                if self._solve(board, col + 1):
                    return True
                board[r][col] = 0
        return False

    def solve(self):
        temp = [row[:] for row in self.board]
        if self._solve(temp, 0):
            self.board = temp
            return True
        return False

    def hint(self):
        temp = [row[:] for row in self.board]
        if not self._solve(temp, 0):
            return None
        missing = [(r, c) for r in range(self.size) for c in range(self.size)
                   if temp[r][c] == 1 and self.board[r][c] == 0]
        if not missing:
            return False
        r, c = random.choice(missing)
        self.board[r][c] = 1
        return (r, c)

    def generate_puzzle(self, num_fixed=2):
        self.board = [[0] * self.size for _ in range(self.size)]
        self.fixed_queens = []

        self.board[random.randrange(self.size)][0] = 1
        self._solve(self.board, 1)

        new_board = [[0] * self.size for _ in range(self.size)]
        for c in random.sample(range(self.size), num_fixed):
            for r in range(self.size):
                if self.board[r][c]:
                    new_board[r][c] = 1
                    self.fixed_queens.append((r, c))
        self.board = new_board

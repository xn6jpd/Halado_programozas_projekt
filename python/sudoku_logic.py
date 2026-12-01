import random

class Sudoku:
    def __init__(self):
        self.board = [[0] * 9 for _ in range(9)]
        self.solution_board = []
        self.fixed_cells = []

    def is_safe(self, board, row, col, num):
        if any(board[row][i] == num or board[i][col] == num for i in range(9)):
            return False
        sr, sc = 3 * (row // 3), 3 * (col // 3)
        return all(board[sr + i][sc + j] != num for i in range(3) for j in range(3))

    def solve(self, board=None):
        b = self.board if board is None else board
        for r in range(9):
            for c in range(9):
                if b[r][c] == 0:
                    for num in range(1, 10):
                        if self.is_safe(b, r, c, num):
                            b[r][c] = num
                            if self.solve(b):
                                return True
                            b[r][c] = 0
                    return False
        return True

    def generate_puzzle(self, remove_count=45):
        self.board = [[0] * 9 for _ in range(9)]
        self.board[0] = random.sample(range(1, 10), 9)
        self.solve(self.board)
        self.solution_board = [row[:] for row in self.board]

        for r, c in random.sample([(r, c) for r in range(9) for c in range(9)], remove_count):
            self.board[r][c] = 0

        self.fixed_cells = [(r, c) for r in range(9) for c in range(9) if self.board[r][c]]

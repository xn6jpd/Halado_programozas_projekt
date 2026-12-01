import random

class Aknakereso:
    def __init__(self, rows=10, cols=10, num_mines=15):
        self.rows = rows
        self.cols = cols
        self.num_mines = num_mines
        self.board = [[0] * self.cols for _ in range(self.rows)]
        self.state = [['H'] * self.cols for _ in range(self.rows)]
        self.is_generated = False
        self.game_over = False

    def _neighbors(self, r, c):
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    yield nr, nc

    def generate_puzzle(self, safe_r, safe_c):
        mines = self.num_mines
        while mines:
            r, c = random.randrange(self.rows), random.randrange(self.cols)
            if self.board[r][c] != -1 and not (abs(r - safe_r) <= 1 and abs(c - safe_c) <= 1):
                self.board[r][c] = -1
                mines -= 1

        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1:
                    self.board[r][c] = sum(self.board[nr][nc] == -1 for nr, nc in self._neighbors(r, c))
        self.is_generated = True

    def reveal(self, r, c):
        if self.state[r][c] != 'H' or self.game_over:
            return
        self.state[r][c] = 'R'
        if self.board[r][c] == -1:
            self.game_over = True
        elif self.board[r][c] == 0:
            for nr, nc in self._neighbors(r, c):
                self.reveal(nr, nc)

    def toggle_flag(self, r, c):
        if self.state[r][c] in ('H', 'F'):
            self.state[r][c] = 'F' if self.state[r][c] == 'H' else 'H'

    def is_won(self):
        return all(self.state[r][c] == 'R' for r in range(self.rows) for c in range(self.cols) if self.board[r][c] != -1)

    def hint(self):
        safe = [(r, c) for r in range(self.rows) for c in range(self.cols)
                if self.state[r][c] == 'H' and self.board[r][c] != -1]
        if not safe:
            return None
        r, c = random.choice(safe)
        self.reveal(r, c)
        return (r, c)

    def solve_step(self):
        changed = False
        for r in range(self.rows):
            for c in range(self.cols):
                if self.state[r][c] == 'R' and self.board[r][c] > 0:
                    hidden = [(nr, nc) for nr, nc in self._neighbors(r, c) if self.state[nr][nc] == 'H']
                    flags = sum(self.state[nr][nc] == 'F' for nr, nc in self._neighbors(r, c))

                    if hidden and self.board[r][c] == flags + len(hidden):
                        for hr, hc in hidden:
                            self.toggle_flag(hr, hc)
                        changed = True
                    elif hidden and self.board[r][c] == flags:
                        for hr, hc in hidden:
                            self.reveal(hr, hc)
                        changed = True
        return changed

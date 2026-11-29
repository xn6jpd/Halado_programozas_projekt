import tkinter as tk
from tkinter import messagebox
from sudoku_logic import Sudoku

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        self.game = Sudoku()
        self.cells = {}
        self.vcmd = (self.root.register(self.validate_input), '%P')

        self.create_widgets()
        self.new_game()

    def validate_input(self, P):
        return P == "" or (len(P) == 1 and P.isdigit() and P != "0")

    def create_widgets(self):
        grid = tk.Frame(self.root, bd=3, bg="black")
        grid.pack(pady=10, padx=10)

        for r in range(9):
            for c in range(9):
                pady = (3 if r % 3 == 0 and r else 1, 1)
                padx = (3 if c % 3 == 0 and c else 1, 1)
                entry = tk.Entry(grid, width=2, font=("Arial", 24, "bold"), justify="center",
                                 validate="key", validatecommand=self.vcmd)
                entry.grid(row=r, column=c, padx=padx, pady=pady, ipady=5)
                self.cells[(r, c)] = entry

        btns = tk.Frame(self.root)
        btns.pack(pady=(0, 10))
        tk.Button(btns, text="Új Játék", command=self.new_game, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Ellenőrzés", command=self.check_solution, width=12, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=12, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)

    def draw_board(self):
        for (r, c), entry in self.cells.items():
            entry.config(state="normal", bg="white")
            entry.delete(0, tk.END)
            val = self.game.board[r][c]
            if val:
                entry.insert(0, str(val))
            if (r, c) in self.game.fixed_cells:
                entry.config(fg="black", state="readonly", readonlybackground="#f2f2f2")
            else:
                entry.config(fg="blue")

    def new_game(self):
        self.game.generate_puzzle()
        self.draw_board()

    def solve_game(self):
        for r in range(9):
            for c in range(9):
                if (r, c) not in self.game.fixed_cells:
                    self.game.board[r][c] = 0
        if self.game.solve():
            self.draw_board()
        else:
            messagebox.showerror("Hiba", "Nem található megoldás!")

    def check_solution(self):
        is_perfect, is_full = True, True
        for r in range(9):
            for c in range(9):
                val = self.cells[(r, c)].get()
                if not val:
                    is_full = False
                    continue
                num = int(val)
                self.game.board[r][c] = 0
                if not self.game.is_safe(self.game.board, r, c, num):
                    self.cells[(r, c)].config(bg="#ffcccc")
                    is_perfect = False
                elif (r, c) not in self.game.fixed_cells:
                    self.cells[(r, c)].config(bg="white")
                self.game.board[r][c] = num

        if is_perfect and is_full:
            messagebox.showinfo("Gratulálok", "Tökéletesen megoldottad a Sudokut!")
        elif not is_perfect:
            messagebox.showwarning("Hiba", "A pirossal jelölt számok ütik egymást!")
        else:
            messagebox.showinfo("Információ", "Eddig minden jó, de még nincs kész a tábla!")

if __name__ == "__main__":
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()
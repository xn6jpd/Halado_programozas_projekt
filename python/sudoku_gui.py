import random
import tkinter as tk
from tkinter import messagebox
from sudoku_logic import Sudoku

LEVELS = {"Könnyű": 30, "Közepes": 45, "Nehéz": 55}

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        self.game = Sudoku()
        self.cells = {}
        self.level_var = tk.StringVar(value="Közepes")
        self.vcmd = (self.root.register(self.validate_input), '%P')

        self.create_widgets()
        self.new_game()

    def validate_input(self, P):
        return P == "" or (len(P) == 1 and P.isdigit() and P != "0")

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Töltsd ki a rácsot 1-től 9-ig számokkal!\n\n"
            "- Minden sorban csak egyszer szerepelhet egy szám.\n"
            "- Minden oszlopban csak egyszer szerepelhet egy szám.\n"
            "- Minden 3x3-as blokkban csak egyszer szerepelhet egy szám.")

    def create_widgets(self):
        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        top = tk.Frame(self.root)
        top.pack(pady=(10, 0))
        tk.Label(top, text="Nehézség:", font=("Arial", 12)).pack(side=tk.LEFT)
        tk.OptionMenu(top, self.level_var, *LEVELS, command=lambda _: self.new_game()).pack(side=tk.LEFT, padx=5)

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
        tk.Button(btns, text="Új Játék", command=self.new_game, width=10, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Segítség", command=self.give_hint, width=10, bg="#f39c12", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Ellenőrzés", command=self.check_solution, width=10, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=10, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=4)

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
        self.game.generate_puzzle(LEVELS[self.level_var.get()])
        self.draw_board()
        self.root.geometry("")

    def give_hint(self):
        candidates = [(r, c) for (r, c), entry in self.cells.items()
                      if (r, c) not in self.game.fixed_cells and entry.get() != str(self.game.solution_board[r][c])]
        if not candidates:
            messagebox.showinfo("Segítség", "Minden mező helyesen ki van töltve!")
            return
        r, c = random.choice(candidates)
        val = self.game.solution_board[r][c]
        self.game.board[r][c] = val
        self.cells[(r, c)].delete(0, tk.END)
        self.cells[(r, c)].insert(0, str(val))
        self.cells[(r, c)].config(fg="#27ae60", bg="white")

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

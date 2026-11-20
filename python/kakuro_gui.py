import tkinter as tk
from tkinter import messagebox
from kakuro_logic import Kakuro

class KakuroGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kakuro")
        self.game = Kakuro()
        self.cells = {}
        self.row_labels = {}
        self.col_labels = {}
        self.vcmd = (self.root.register(self.validate_input), '%P')

        self.create_widgets()
        self.new_game()

    def validate_input(self, P):
        return P == "" or (len(P) == 1 and P.isdigit() and P != "0")

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Írj számokat (1-9) a fehér mezőkbe!\n\n"
            "1. A számok összege egyezzen meg a sor/oszlop elején lévő számmal.\n"
            "2. Egy soron vagy oszlopon belül nem ismétlődhetnek a számok!")

    def create_widgets(self):
        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        grid = tk.Frame(self.root, bg="#2c3e50", bd=2)
        grid.pack(pady=(45, 10), padx=20)

        for r in range(self.game.size):
            for c in range(self.game.size):
                if r == 0 and c == 0:
                    tk.Label(grid, bg="#2c3e50", width=4, height=2).grid(row=r, column=c, padx=1, pady=1)
                elif r == 0:
                    lbl = tk.Label(grid, bg="#34495e", fg="white", font=("Arial", 14, "bold"), width=4, height=2)
                    lbl.grid(row=r, column=c, padx=1, pady=1)
                    self.col_labels[c] = lbl
                elif c == 0:
                    lbl = tk.Label(grid, bg="#34495e", fg="white", font=("Arial", 14, "bold"), width=4, height=2)
                    lbl.grid(row=r, column=c, padx=1, pady=1)
                    self.row_labels[r] = lbl
                else:
                    entry = tk.Entry(grid, width=3, font=("Arial", 20, "bold"), justify="center",
                                     bd=0, validate="key", validatecommand=self.vcmd)
                    entry.grid(row=r, column=c, padx=1, pady=1, ipady=5)
                    self.cells[(r, c)] = entry

        btns = tk.Frame(self.root)
        btns.pack(pady=10)
        tk.Button(btns, text="Új Feladvány", command=self.new_game, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Ellenőrzés", command=self.check_solution, width=12, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=12, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)

    def new_game(self):
        self.game.generate_puzzle()
        for entry in self.cells.values():
            entry.delete(0, tk.END)
            entry.config(fg="black")
        for c in range(1, self.game.size):
            self.col_labels[c].config(text=f"{self.game.col_clues[c]}\n▼", fg="white")
        for r in range(1, self.game.size):
            self.row_labels[r].config(text=f"{self.game.row_clues[r]} ►", fg="white")

    def solve_game(self):
        if self.game.solve():
            for r in range(1, self.game.size):
                for c in range(1, self.game.size):
                    self.cells[(r, c)].delete(0, tk.END)
                    self.cells[(r, c)].insert(0, str(self.game.board[r][c]))
                    self.cells[(r, c)].config(fg="blue")
            for lbl in self.col_labels.values(): lbl.config(fg="#2ecc71")
            for lbl in self.row_labels.values(): lbl.config(fg="#2ecc71")

    def check_solution(self):
        board = [[int(self.cells[(r, c)].get() or 0) if r > 0 and c > 0 else 0
                  for c in range(self.game.size)] for r in range(self.game.size)]

        is_perfect = True
        is_full = True

        for r in range(1, self.game.size):
            vals = board[r][1:]
            if 0 in vals: is_full = False
            no_dup = len(set(vals) - {0}) == len([x for x in vals if x != 0])

            if 0 not in vals and sum(vals) == self.game.row_clues[r] and no_dup:
                self.row_labels[r].config(fg="#2ecc71")
            elif 0 not in vals or sum(vals) > self.game.row_clues[r] or not no_dup:
                self.row_labels[r].config(fg="#e74c3c")
                is_perfect = False

        for c in range(1, self.game.size):
            vals = [board[i][c] for i in range(1, self.game.size)]
            if 0 in vals: is_full = False
            no_dup = len(set(vals) - {0}) == len([x for x in vals if x != 0])

            if 0 not in vals and sum(vals) == self.game.col_clues[c] and no_dup:
                self.col_labels[c].config(fg="#2ecc71")
            elif 0 not in vals or sum(vals) > self.game.col_clues[c] or not no_dup:
                self.col_labels[c].config(fg="#e74c3c")
                is_perfect = False

        if is_perfect and is_full:
            messagebox.showinfo("Gratulálok", "Tökéletesen megoldottad a Kakurot!")
        elif not is_perfect:
            messagebox.showwarning("Hiba", "A pirossal jelölt sorokban/oszlopokban hiba van!")

if __name__ == "__main__":
    root = tk.Tk()
    KakuroGUI(root)
    root.mainloop()

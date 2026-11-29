import tkinter as tk
from tkinter import messagebox
from aknakereso_logic import Aknakereso

COLORS = ("black", "blue", "green", "red", "purple", "maroon", "turquoise", "black", "gray")

class AknakeresoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aknakereső")
        self.game = Aknakereso()
        self.buttons = {}
        self.create_widgets()

    def create_widgets(self):
        grid = tk.Frame(self.root, bd=2, relief="sunken", bg="#bdc3c7")
        grid.pack(pady=10, padx=10)

        for r in range(self.game.rows):
            for c in range(self.game.cols):
                btn = tk.Button(grid, width=2, height=1, font=("Arial", 12, "bold"), relief="raised")
                btn.bind("<Button-1>", lambda e, row=r, col=c: self.on_left_click(row, col))
                btn.bind("<Button-3>", lambda e, row=r, col=c: self.on_right_click(row, col))
                btn.grid(row=r, column=c, padx=1, pady=1)
                self.buttons[(r, c)] = btn

        btns = tk.Frame(self.root)
        btns.pack(pady=(0, 10))
        tk.Button(btns, text="Új Játék", command=self.new_game, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Logikai Megoldás", command=self.auto_solve, width=15, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)

    def update_gui(self):
        for (r, c), btn in self.buttons.items():
            state = self.game.state[r][c]
            if state == 'H':
                btn.config(text="", bg="#ecf0f1", relief="raised")
            elif state == 'F':
                btn.config(text="🚩", fg="red", bg="#ecf0f1", relief="raised")
            else:
                val = self.game.board[r][c]
                if val == -1:
                    btn.config(text="💣", bg="red", relief="sunken")
                else:
                    btn.config(text=str(val) if val else "", fg=COLORS[val], bg="white", relief="sunken")

    def on_left_click(self, r, c):
        if self.game.game_over or self.game.state[r][c] == 'F':
            return
        if not self.game.is_generated:
            self.game.generate_puzzle(r, c)
        self.game.reveal(r, c)
        self.update_gui()
        self.check_game_state()

    def on_right_click(self, r, c):
        if not self.game.game_over and self.game.state[r][c] != 'R':
            self.game.toggle_flag(r, c)
            self.update_gui()

    def auto_solve(self):
        if not self.game.is_generated:
            messagebox.showinfo("Tipp", "Előbb kattints a táblára valahol!")
            return
        progressed = True
        while progressed and not self.game.game_over and not self.game.is_won():
            progressed = self.game.solve_step()
        self.update_gui()
        if not progressed and not self.game.is_won():
            messagebox.showwarning("Elakadás", "A tiszta logika elakadt! Innen tippelni kellene.")
        self.check_game_state()

    def check_game_state(self):
        if self.game.game_over:
            for r in range(self.game.rows):
                for c in range(self.game.cols):
                    if self.game.board[r][c] == -1:
                        self.game.state[r][c] = 'R'
            self.update_gui()
            messagebox.showerror("Bumm!", "Ráléptél egy aknára! A játéknak vége.")
        elif self.game.is_won():
            messagebox.showinfo("Gratulálok!", "Sikeresen megtaláltad az összes aknát!")

    def new_game(self):
        self.game = Aknakereso()
        self.update_gui()

if __name__ == "__main__":
    root = tk.Tk()
    AknakeresoGUI(root)
    root.mainloop()
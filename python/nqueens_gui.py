import tkinter as tk
from tkinter import messagebox
from nqueens_logic import NQueens

LEVELS = {
    "Könnyű (6x6)": (6, 70, 2),
    "Közepes (8x8)": (8, 60, 3),
    "Nehéz (10x10)": (10, 50, 4),
}

class NQueensGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("N-Királynő")
        self.level_var = tk.StringVar(value="Közepes (8x8)")

        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        top = tk.Frame(self.root)
        top.pack(pady=(10, 0))
        tk.Label(top, text="Nehézség:", font=("Arial", 12)).pack(side=tk.LEFT)
        tk.OptionMenu(top, self.level_var, *LEVELS, command=self.change_level).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(self.root, bg="white", highlightthickness=1, highlightbackground="black")
        self.canvas.pack(pady=10, padx=10)
        self.canvas.bind("<Button-1>", self.on_click)

        btns = tk.Frame(self.root)
        btns.pack(pady=(0, 10))
        tk.Button(btns, text="Új Játék", command=self.new_game, width=10, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Segítség", command=self.give_hint, width=10, bg="#f39c12", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Ellenőrzés", command=self.check_solution, width=10, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=10, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=4)

        self.change_level(self.level_var.get())

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            f"Helyezz el {self.size} királynőt úgy, hogy egyik se üsse a másikat!\n\n"
            "- Nem lehet két királynő egy sorban, oszlopban vagy átlóban.\n"
            "- A kék királynők fixek, az üres mezőkre kattintva tehetsz le újakat.")

    def change_level(self, level):
        self.size, self.cell_size, self.num_fixed = LEVELS[level]
        self.game = NQueens(self.size)
        dim = self.size * self.cell_size
        self.canvas.config(width=dim, height=dim)
        self.new_game()
        self.root.geometry("")

    def draw_board(self, errors=()):
        self.canvas.delete("all")
        font_size = int(self.cell_size * 0.6)
        for r in range(self.size):
            for c in range(self.size):
                x0, y0 = c * self.cell_size, r * self.cell_size
                color = "#ffcccc" if (r, c) in errors else ("#ecf0f1" if (r + c) % 2 == 0 else "#bdc3c7")
                self.canvas.create_rectangle(x0, y0, x0 + self.cell_size, y0 + self.cell_size, fill=color, outline="")

                if self.game.board[r][c]:
                    text_color = "red" if (r, c) in errors else ("blue" if (r, c) in self.game.fixed_queens else "black")
                    self.canvas.create_text(x0 + self.cell_size // 2, y0 + self.cell_size // 2,
                                            text="♛", font=("Arial", font_size), fill=text_color)

    def on_click(self, event):
        r, c = event.y // self.cell_size, event.x // self.cell_size
        if 0 <= r < self.size and 0 <= c < self.size and (r, c) not in self.game.fixed_queens:
            self.game.board[r][c] ^= 1
            self.draw_board()

    def new_game(self):
        self.game.generate_puzzle(self.num_fixed)
        self.draw_board()

    def give_hint(self):
        res = self.game.hint()
        if res is None:
            messagebox.showwarning("Segítség", "A jelenlegi elrendezésből nem oldható meg! Vegyél le bábukat!")
        elif res is False:
            messagebox.showinfo("Segítség", "Már minden királynő a helyén van!")
        else:
            self.draw_board()

    def solve_game(self):
        if self.game.solve():
            self.draw_board()
        else:
            messagebox.showerror("Hiba", "A jelenlegi elrendezésből nem oldható meg! Vegyél le bábukat!")

    def check_solution(self):
        queens = [(r, c) for r in range(self.size) for c in range(self.size) if self.game.board[r][c]]
        errors = [pos for pos in queens if not self.game.is_safe(self.game.board, *pos)]
        self.draw_board(errors)

        if errors:
            messagebox.showwarning("Hiba", "A piros hátterű királynők ütésben vannak!")
        elif len(queens) < self.size:
            messagebox.showinfo("Információ", f"Eddig jó, de még nincs lent mind! ({len(queens)}/{self.size})")
        else:
            messagebox.showinfo("Gratulálok", f"Tökéletes! Mind a {self.size} királynő biztonságban van.")

if __name__ == "__main__":
    root = tk.Tk()
    NQueensGUI(root)
    root.mainloop()

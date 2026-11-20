import tkinter as tk
from tkinter import messagebox
from nonogram_logic import Nonogram

# (méret, cella méret, fejléc méret, betűméret)
LEVELS = {
    "Könnyű (5x5)": (5, 50, 100, 12),
    "Közepes (10x10)": (10, 35, 120, 9),
    "Nehéz (15x15)": (15, 25, 150, 9),
}

class NonogramGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Nonogram")
        self.level_var = tk.StringVar(value="Könnyű (5x5)")

        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        top = tk.Frame(self.root)
        top.pack(pady=(10, 0))
        tk.Label(top, text="Nehézség:", font=("Arial", 12)).pack(side=tk.LEFT)
        tk.OptionMenu(top, self.level_var, *LEVELS, command=self.change_level).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.pack(pady=10, padx=10)
        self.canvas.bind("<Button-1>", self.on_click)

        btns = tk.Frame(self.root)
        btns.pack(pady=5)
        tk.Button(btns, text="Új Játék", command=self.new_game, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Ellenőrzés", command=self.check_solution, width=12, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=12, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)

        self.change_level(self.level_var.get())

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Fejtsd meg a rejtett képet!\n\n"
            "A számok jelzik, hogy az adott sorban/oszlopban hány egybefüggő fekete blokk van.\n\n"
            "Irányítás:\n"
            "- 1. klikk: Fekete mező\n"
            "- 2. klikk: Szürke mező (biztosan üres)\n"
            "- 3. klikk: Visszaállítás üresre")

    def change_level(self, level):
        self.size, self.cell_size, self.header_size, self.font_size = LEVELS[level]
        self.game = Nonogram(self.size)
        dim = self.header_size + self.size * self.cell_size
        self.canvas.config(width=dim, height=dim)
        self.new_game()

    def draw_grid(self):
        self.canvas.delete("all")
        colors = ("white", "black", "#cccccc")

        for c in range(self.size):
            x = self.header_size + c * self.cell_size + self.cell_size // 2
            text = "\n".join(map(str, self.game.col_clues[c]))
            self.canvas.create_text(x, self.header_size - 5, text=text, anchor="s",
                                    font=("Arial", self.font_size, "bold"), fill=self.col_colors[c])

        for r in range(self.size):
            y = self.header_size + r * self.cell_size + self.cell_size // 2
            text = " ".join(map(str, self.game.row_clues[r]))
            self.canvas.create_text(self.header_size - 5, y, text=text, anchor="e",
                                    font=("Arial", self.font_size, "bold"), fill=self.row_colors[r])

        for r in range(self.size):
            for c in range(self.size):
                x0 = self.header_size + c * self.cell_size
                y0 = self.header_size + r * self.cell_size
                self.canvas.create_rectangle(x0, y0, x0 + self.cell_size, y0 + self.cell_size,
                                             fill=colors[self.user_grid[r][c]], outline="black")

    def on_click(self, event):
        c = (event.x - self.header_size) // self.cell_size
        r = (event.y - self.header_size) // self.cell_size
        if 0 <= r < self.size and 0 <= c < self.size:
            self.user_grid[r][c] = (self.user_grid[r][c] + 1) % 3
            self.row_colors = ["black"] * self.size
            self.col_colors = ["black"] * self.size
            self.draw_grid()

    def new_game(self):
        self.game.generate_puzzle()
        self.user_grid = [[0] * self.size for _ in range(self.size)]
        self.row_colors = ["black"] * self.size
        self.col_colors = ["black"] * self.size
        self.draw_grid()

    def solve_game(self):
        self.user_grid = self.game.solve()
        self.row_colors = ["green"] * self.size
        self.col_colors = ["green"] * self.size
        self.draw_grid()

    def check_solution(self):
        test = [[1 if v == 1 else 0 for v in row] for row in self.user_grid]
        self.row_colors = ["green" if self.game._get_clues(test[r]) == self.game.row_clues[r] else "red"
                           for r in range(self.size)]
        self.col_colors = ["green" if self.game._get_clues([test[r][c] for r in range(self.size)]) == self.game.col_clues[c] else "red"
                           for c in range(self.size)]
        self.draw_grid()

        if "red" not in self.row_colors and "red" not in self.col_colors:
            messagebox.showinfo("Gratulálok", "Tökéletes megoldás!")
        else:
            messagebox.showwarning("Hiba", "A pirossal jelölt sorokban vagy oszlopokban hiba van!")

if __name__ == "__main__":
    root = tk.Tk()
    NonogramGUI(root)
    root.mainloop()

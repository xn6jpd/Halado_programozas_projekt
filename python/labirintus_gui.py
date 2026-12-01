import tkinter as tk
from tkinter import messagebox
from labirintus_logic import Labirintus

LEVELS = {
    "Könnyű (11x11)": (11, 40),
    "Közepes (15x15)": (15, 30),
    "Nehéz (31x31)": (31, 18),
}

class LabirintusGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Labirintus")
        self.level_var = tk.StringVar(value="Közepes (15x15)")

        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        top = tk.Frame(self.root)
        top.pack(pady=(10, 0))
        tk.Label(top, text="Nehézség:", font=("Arial", 12)).pack(side=tk.LEFT)
        tk.OptionMenu(top, self.level_var, *LEVELS, command=self.change_level).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.pack(pady=10, padx=10)

        btns = tk.Frame(self.root)
        btns.pack(pady=(0, 10))
        tk.Button(btns, text="Új Játék", command=self.new_game, width=10, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Segítség", command=self.give_hint, width=10, bg="#f39c12", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Megoldás", command=self.solve_game, width=10, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=4)

        for key, d in (("<Up>", (-1, 0)), ("<Down>", (1, 0)), ("<Left>", (0, -1)), ("<Right>", (0, 1))):
            self.root.bind(key, lambda e, dr=d[0], dc=d[1]: self.move_player(dr, dc))

        self.change_level(self.level_var.get())

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Juss el a Start mezőtől a Cél mezőig!\n\n"
            "- Zöld négyzet: Te vagy\n"
            "- Piros négyzet: A Cél\n"
            "- Fekete: Falak\n\n"
            "Irányítás: Használd a billentyűzet NYÍL gombjait!")

    def change_level(self, level):
        size, self.cell_size = LEVELS[level]
        self.game = Labirintus(size)
        dim = self.game.size * self.cell_size
        self.canvas.config(width=dim, height=dim)
        self.new_game()
        self.root.geometry("")

    def new_game(self):
        self.game.generate_puzzle()
        self.player_pos = list(self.game.start)
        self.draw_labirintus()

    def draw_labirintus(self, path=()):
        self.canvas.delete("all")
        for r in range(self.game.size):
            for c in range(self.game.size):
                x0, y0 = c * self.cell_size, r * self.cell_size
                color = "black" if self.game.grid[r][c] else "white"
                if (r, c) in path:
                    color = "#aed6f1"
                if (r, c) == self.game.end:
                    color = "#e74c3c"
                self.canvas.create_rectangle(x0, y0, x0 + self.cell_size, y0 + self.cell_size, fill=color, outline="gray")

        pr, pc = self.player_pos
        x0, y0 = pc * self.cell_size, pr * self.cell_size
        self.canvas.create_rectangle(x0 + 2, y0 + 2, x0 + self.cell_size - 2, y0 + self.cell_size - 2,
                                     fill="#2ecc71", outline="darkgreen", width=2)

    def move_player(self, dr, dc):
        nr, nc = self.player_pos[0] + dr, self.player_pos[1] + dc
        if 0 <= nr < self.game.size and 0 <= nc < self.game.size and self.game.grid[nr][nc] == 0:
            self.player_pos = [nr, nc]
            self.draw_labirintus()
            if tuple(self.player_pos) == self.game.end:
                messagebox.showinfo("Gratulálok!", "Sikeresen kijutottál a labirintusból!")

    def give_hint(self):
        path = self.game.solve(tuple(self.player_pos))
        if len(path) > 1:
            self.player_pos = list(path[1])
            self.draw_labirintus([path[1]])
            if tuple(self.player_pos) == self.game.end:
                messagebox.showinfo("Gratulálok!", "Sikeresen kijutottál a labirintusból!")

    def solve_game(self):
        path = self.game.solve(tuple(self.player_pos))
        if path:
            self.draw_labirintus(path)
        else:
            messagebox.showerror("Hiba", "Nincs elérhető útvonal a célig!")

if __name__ == "__main__":
    root = tk.Tk()
    LabirintusGUI(root)
    root.focus_set()
    root.mainloop()

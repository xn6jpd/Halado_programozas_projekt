import tkinter as tk
from tkinter import messagebox
from lampa_logic import Lampa

LEVELS = {
    "Könnyű (3x3)": (3, 5, 8, 4),
    "Közepes (5x5)": (5, 15, 6, 3),
    "Nehéz (7x7)": (7, 25, 4, 2),
}

class LampaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Lámpa kapcsoló")
        self.level_var = tk.StringVar(value="Közepes (5x5)")

        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        top = tk.Frame(self.root)
        top.pack(pady=(10, 0))
        tk.Label(top, text="Nehézség:", font=("Arial", 12)).pack(side=tk.LEFT)
        tk.OptionMenu(top, self.level_var, *LEVELS, command=self.change_level).pack(side=tk.LEFT, padx=5)

        self.board_container = tk.Frame(self.root)
        self.board_container.pack(pady=10, padx=10)

        btns = tk.Frame(self.root)
        btns.pack(pady=(0, 10))
        tk.Button(btns, text="Új Játék", command=self.new_game, width=10, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Segítség", command=self.give_hint, width=10, bg="#f39c12", fg="white").pack(side=tk.LEFT, padx=4)
        tk.Button(btns, text="Megoldás", command=self.show_solution, width=10, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=4)

        self.change_level(self.level_var.get())

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Kapcsold le az összes lámpát (legyen minden mező sötétszürke)!\n\n"
            "Ha rákattintasz egy mezőre, az megváltoztatja a saját és a 4 közvetlen "
            "szomszédjának (fel, le, balra, jobbra) állapotát.")

    def change_level(self, level):
        size, self.clicks, w, h = LEVELS[level]
        self.game = Lampa(size)
        for widget in self.board_container.winfo_children():
            widget.destroy()
        self.buttons = {}

        grid = tk.Frame(self.board_container, bd=3, relief="solid", bg="black")
        grid.pack()
        for r in range(size):
            for c in range(size):
                btn = tk.Button(grid, width=w, height=h, relief="raised",
                                command=lambda row=r, col=c: self.on_click(row, col))
                btn.grid(row=r, column=c, padx=2, pady=2)
                self.buttons[(r, c)] = btn

        self.new_game()
        self.root.geometry("")

    def draw_board(self, hints=()):
        for r in range(self.game.size):
            for c in range(self.game.size):
                color = "#2ecc71" if (r, c) in hints else ("#f1c40f" if self.game.board[r][c] else "#34495e")
                self.buttons[(r, c)].config(bg=color)

    def on_click(self, r, c):
        self.game.toggle(r, c)
        self.draw_board()
        if self.game.is_solved():
            messagebox.showinfo("Gratulálok", "Minden lámpát leoltottál!")

    def new_game(self):
        self.game.generate_puzzle(self.clicks)
        self.draw_board()

    def give_hint(self):
        clicks = self.game.solve()
        if clicks:
            self.draw_board(hints=[clicks[0]])
        elif self.game.is_solved():
            messagebox.showinfo("Segítség", "Már minden lámpa le van oltva!")
        else:
            messagebox.showerror("Hiba", "Nem található megoldás!")

    def show_solution(self):
        clicks = self.game.solve()
        if clicks:
            self.draw_board(hints=clicks)
            messagebox.showinfo("Megoldás", "Kattints a ZÖLD színnel jelölt mezőkre!")
        else:
            messagebox.showerror("Hiba", "Nem található megoldás!")

if __name__ == "__main__":
    root = tk.Tk()
    LampaGUI(root)
    root.mainloop()

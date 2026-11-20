import tkinter as tk
from tkinter import messagebox
from lampa_logic import Lampa

class LampaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Lámpa kapcsoló")
        self.game = Lampa()
        self.buttons = {}

        self.create_widgets()
        self.new_game()

    def show_help(self):
        messagebox.showinfo("Játékszabályok",
            "Kapcsold le az összes lámpát (legyen minden mező sötétszürke)!\n\n"
            "Ha rákattintasz egy mezőre, az megváltoztatja a saját és a 4 közvetlen "
            "szomszédjának (fel, le, balra, jobbra) állapotát.")

    def create_widgets(self):
        tk.Button(self.root, text="ℹ", font=("Arial", 14, "bold"), bg="#f39c12", fg="white",
                  bd=0, cursor="hand2", command=self.show_help).place(x=10, y=10)

        grid = tk.Frame(self.root, bd=3, relief="solid", bg="black")
        grid.pack(pady=(45, 10), padx=10)

        for r in range(self.game.size):
            for c in range(self.game.size):
                btn = tk.Button(grid, width=6, height=3, relief="raised",
                                command=lambda row=r, col=c: self.on_click(row, col))
                btn.grid(row=r, column=c, padx=2, pady=2)
                self.buttons[(r, c)] = btn

        btns = tk.Frame(self.root)
        btns.pack(pady=10)
        tk.Button(btns, text="Új Játék", command=self.new_game, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btns, text="Megoldás", command=self.show_solution, width=12, bg="#e67e22", fg="white").pack(side=tk.LEFT, padx=5)

    def draw_board(self, hints=()):
        for r in range(self.game.size):
            for c in range(self.game.size):
                if (r, c) in hints:
                    color = "#2ecc71"
                else:
                    color = "#f1c40f" if self.game.board[r][c] else "#34495e"
                self.buttons[(r, c)].config(bg=color)

    def on_click(self, r, c):
        self.game.toggle(r, c)
        self.draw_board()
        if self.game.is_solved():
            messagebox.showinfo("Gratulálok", "Minden lámpát leoltottál!")

    def new_game(self):
        self.game.generate_puzzle()
        self.draw_board()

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

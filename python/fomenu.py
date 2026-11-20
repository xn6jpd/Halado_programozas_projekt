import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Játék Központ")
        self.root.geometry("400x600")
        self.root.configure(bg="#2c3e50")

        title = tk.Label(
            self.root, text="Logikai Játékgyűjtemény", 
            font=("Arial", 20, "bold"), bg="#2c3e50", fg="white"
        )
        title.pack(pady=30)

        self.games = [
            ("Sudoku", "sudoku_gui.py", "#3498db"),
            ("Labirintus", "labirintus_gui.py", "#2ecc71"),
            ("Nonogram", "nonogram_gui.py", "#9b59b6"),
            ("Lámpa oltogatós", "lampa_gui.py", "#f1c40f"),
            ("8-Királynő", "nqueens_gui.py", "#e67e22"),
            ("Aknakereső", "aknakereso_gui.py", "#e74c3c"),
            ("Kakuro", "kakuro_gui.py", "#8e44ad")
        ]

        self.create_buttons()

    def create_buttons(self):
        """Létrehozza a menü gombjait a listából."""
        for name, script, color in self.games:
            btn = tk.Button(
                self.root, text=name, font=("Arial", 14, "bold"), 
                bg=color, fg="white", cursor="hand2", relief="raised",
                command=lambda s=script: self.launch_game(s)
            )
            btn.pack(pady=10, fill="x", padx=50, ipady=5)

    def launch_game(self, script_name):
        """Elindítja a kiválasztott játékot egy különálló folyamatként."""
        if not os.path.exists(script_name):
            messagebox.showerror("Hiba", f"A '{script_name}' fájl nem található!\nEllenőrizd, hogy átnevezted-e és egy mappában vannak-e.")
            return

        try:
            subprocess.Popen([sys.executable, script_name])
        except Exception as e:
            messagebox.showerror("Hiba", f"Nem sikerült elindítani a játékot:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MainMenu(root)
    root.mainloop()
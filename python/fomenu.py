import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

GAMES = [
    ("Sudoku", "sudoku_gui.py", "#3498db"),
    ("Labirintus", "labirintus_gui.py", "#2ecc71"),
    ("Nonogram", "nonogram_gui.py", "#9b59b6"),
    ("Lámpa oltogatós", "lampa_gui.py", "#f1c40f"),
    ("8-Királynő", "nqueens_gui.py", "#e67e22"),
    ("Aknakereső", "aknakereso_gui.py", "#e74c3c"),
    ("Kakuro", "kakuro_gui.py", "#8e44ad"),
]

def launch_game(script):
    if not os.path.exists(script):
        messagebox.showerror("Hiba", f"A '{script}' fájl nem található!")
        return
    subprocess.Popen([sys.executable, script])

root = tk.Tk()
root.title("Játék Központ")
root.geometry("400x600")
root.configure(bg="#2c3e50")

tk.Label(root, text="Logikai Játékgyűjtemény", font=("Arial", 20, "bold"),
         bg="#2c3e50", fg="white").pack(pady=30)

for name, script, color in GAMES:
    tk.Button(root, text=name, font=("Arial", 14, "bold"), bg=color, fg="white",
              cursor="hand2", command=lambda s=script: launch_game(s)).pack(pady=10, fill="x", padx=50, ipady=5)

root.mainloop()

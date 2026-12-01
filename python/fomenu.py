import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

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
    path = os.path.join(BASE_DIR, script)
    if not os.path.exists(path):
        messagebox.showerror("Hiba", f"Nem található:\n{path}")
        return
    subprocess.Popen([sys.executable, path], cwd=BASE_DIR)

root = tk.Tk()
root.title("Játék Központ")
root.configure(bg="#2c3e50")

frame = tk.Frame(root, bg="#2c3e50")
frame.pack(padx=40, pady=25)

tk.Label(frame, text="Logikai Játékgyűjtemény", font=("Arial", 20, "bold"),
         bg="#2c3e50", fg="white").pack(pady=(0, 20))

for name, script, color in GAMES:
    tk.Button(frame, text=name, font=("Arial", 14, "bold"), bg=color, fg="white",
              cursor="hand2", command=lambda s=script: launch_game(s)).pack(pady=6, fill="x", ipady=5)

root.mainloop()

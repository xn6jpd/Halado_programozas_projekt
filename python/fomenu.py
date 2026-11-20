import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GAMES = [
    ("Nonogram", "nonogram_gui.py", "#9b59b6"),
    ("Lámpa oltogatós", "lampa_gui.py", "#f1c40f"),
    ("8-Királynő", "nqueens_gui.py", "#e67e22"),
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
root.geometry("400x600")
root.configure(bg="#2c3e50")

tk.Label(root, text="Logikai Játékgyűjtemény", font=("Arial", 20, "bold"),
         bg="#2c3e50", fg="white").pack(pady=30)

for name, script, color in GAMES:
    tk.Button(root, text=name, font=("Arial", 14, "bold"), bg=color, fg="white",
              cursor="hand2", command=lambda s=script: launch_game(s)).pack(pady=10, fill="x", padx=50, ipady=5)

root.mainloop()

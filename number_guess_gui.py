import tkinter as tk
from tkinter import ttk
import random
import json
import os

HIGHSCORE_FILE = "highscores.json"


def load_highscores():
    if not os.path.exists(HIGHSCORE_FILE):
        return {"Easy": None, "Medium": None, "Hard": None}
    with open(HIGHSCORE_FILE, "r") as f:
        return json.load(f)


def save_highscores(scores):
    with open(HIGHSCORE_FILE, "w") as f:
        json.dump(scores, f, indent=4)


secret = None
attempts = 0
max_attempts = 0


def set_feedback(msg, color="white"):
    feedback.config(text=msg, fg=color)


def start_game():
    global secret, attempts, max_attempts
    secret = random.randint(1, 100)
    attempts = 0

    diff = difficulty_var.get()
    max_attempts = 15 if diff == "Easy" else 10 if diff == "Medium" else 7

    guess_entry.config(state="normal")
    guess_btn.config(state="normal")
    guess_entry.delete(0, tk.END)
    guess_entry.focus_set()
    set_feedback(
        f"🔄 New {diff} game! You have {max_attempts} attempts.", "white")


def check_guess(event=None):
    global attempts, secret, max_attempts
    if secret is None:
        set_feedback("Press Start first.", "orange")
        return

    raw = guess_entry.get().strip()
    if not raw.isdigit():
        set_feedback("❌ Enter digits only.", "red")
        return

    n = int(raw)
    if not (1 <= n <= 100):
        set_feedback("❌ Stay within 1–100.", "red")
        return

    attempts += 1
    tries_left = max_attempts - attempts

    if n < secret:
        set_feedback(f"⬇️ Too low! ({tries_left} left)", "red")
    elif n > secret:
        set_feedback(f"⬆️ Too high! ({tries_left} left)", "red")
    else:
        set_feedback(f"✅ Correct! You got it in {attempts} tries.", "green")
        guess_btn.config(state="disabled")
        guess_entry.config(state="disabled")
        return

    if attempts >= max_attempts:
        set_feedback(f"😢 Out of tries! The number was {secret}.", "orange")
        guess_btn.config(state="disabled")
        guess_entry.config(state="disabled")

    # quality of life
    guess_entry.delete(0, tk.END)
    guess_entry.focus_set()


# --- UI ---
root = tk.Tk()
root.title("🎯 Number Guess")
root.geometry("520x500")
root.configure(bg="#2b2d42")
highscores = load_highscores()

title_lbl = tk.Label(root, text="Guess The Number ", font=(
    "Helvetica", 22, "bold"), bg="#2b2d42", fg="#edf2f4")
title_lbl.pack(pady=20)

card = tk.Frame(root, bg="#3a3d5c")
card.pack(pady=10, padx=20, fill="x")
card.configure(padx=16, pady=16)

row1 = tk.Frame(card, bg="#3a3d5c")
row1.pack(fill="x")

tk.Label(row1, text="Difficulty", font=("Helvetica", 12),
         bg="#3a3d5c", fg="#edf2f4").pack(side="left")
difficulty_var = tk.StringVar(value="Easy")
difficulty_box = ttk.Combobox(row1, textvariable=difficulty_var, values=[
                              "Easy", "Medium", "Hard"], state="readonly", font=("Helvetica", 12), width=10)
difficulty_box.pack(side="left", padx=10)

start_btn = tk.Button(row1, text="▶ Start", font=("Helvetica", 12, "bold"),
                      bg="#8d99ae", fg="white", activebackground="#ef233c",
                      relief="flat", padx=12, pady=6, command=start_game)
start_btn.pack(side="right")

row2 = tk.Frame(card, bg="#3a3d5c")
row2.pack(fill="x", pady=(16, 6))
tk.Label(row2, text="Your guess (1–100)", font=("Helvetica", 13),
         bg="#3a3d5c", fg="#edf2f4").pack(anchor="w")
guess_entry = tk.Entry(row2, font=("Helvetica", 14),
                       justify="center", state="disabled")
guess_entry.pack(fill="x", pady=6, ipady=6)
guess_entry.bind("<Return>", check_guess)  # press Enter to guess

guess_btn = tk.Button(card, text="Guess", font=("Helvetica", 14, "bold"),
                      bg="#ef233c", fg="white", activebackground="#d90429",
                      relief="flat", padx=16, pady=8, state="disabled", command=check_guess)
guess_btn.pack(pady=6)

feedback = tk.Label(card, text="Click Start to begin.", font=(
    "Helvetica", 13, "bold"), bg="#3a3d5c", fg="white", wraplength=440, justify="center")
feedback.pack(pady=10)

# Subtle footer / status
status = tk.Label(root, text="Tip: Press Enter to submit",
                  font=("Helvetica", 10), bg="#2b2d42", fg="#8d99ae")
status.pack(side="bottom", pady=4)

root.mainloop()

import tkinter as tk
from tkinter import messagebox

# --------------- Base Theme Colors ---------------
BG_MAIN = "#BADBF7"
BG_FRAME = "#B7DEEF"
FG_TEXT = "#212121"
BTN_PRIMARY = "#007ACC"
BTN_SECONDARY = "#4CAF50"
BTN_DANGER = "#E53E3E"
ENTRY_BG = "#B6DCF1"

# ---------------- Login Page ----------------
def open_login_page():
    login_win = tk.Toplevel(root)
    login_win.title("Login")
    login_win.geometry("420x380")
    login_win.configure(bg=BG_FRAME)

    tk.Label(login_win, text="🔐 Login", font=("Arial", 22, "bold"),
             fg=FG_TEXT, bg=BG_FRAME).pack(pady=15)

    tk.Label(login_win, text="Enter your credentials to securely login.",
             fg=FG_TEXT, bg=BG_FRAME, font=("Arial", 10)).pack(pady=(0,10))

    tk.Label(login_win, text="Username", fg=FG_TEXT, bg=BG_FRAME,
             font=("Arial", 12)).pack(anchor="w", padx=30)
    entry_user = tk.Entry(login_win, font=("Arial", 12), bg=ENTRY_BG)
    entry_user.pack(padx=30, pady=5, fill="x")

    tk.Label(login_win, text="Password", fg=FG_TEXT, bg=BG_FRAME,
             font=("Arial", 12)).pack(anchor="w", padx=30, pady=(10, 0))
    entry_pass = tk.Entry(login_win, show="*", font=("Arial", 12), bg=ENTRY_BG)
    entry_pass.pack(padx=30, pady=5, fill="x")

    def submit_login():
        if entry_user.get() == "admin" and entry_pass.get() == "1234":
            messagebox.showinfo("Login Success", f"Welcome back, {entry_user.get()}!")
            login_win.destroy()
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    btn_frame = tk.Frame(login_win, bg=BG_FRAME)
    btn_frame.pack(pady=20)

    tk.Button(btn_frame, text="Submit", bg=BTN_PRIMARY, fg="white",
              font=("Arial", 11, "bold"), width=12, command=submit_login).grid(row=0, column=0, padx=8)
    tk.Button(btn_frame, text="Clear", bg=BTN_SECONDARY, fg="white",
              font=("Arial", 11, "bold"), width=12,
              command=lambda: (entry_user.delete(0, "end"), entry_pass.delete(0, "end"))).grid(row=0, column=1)
    tk.Button(btn_frame, text="Close", bg=BTN_DANGER, fg="white",
              font=("Arial", 11, "bold"), width=12, command=login_win.destroy).grid(row=0, column=2)

# ---------------- Sign Up Page ----------------
def open_signup_page():
    signup_win = tk.Toplevel(root)
    signup_win.title("Sign Up")
    signup_win.geometry("450x500")
    signup_win.configure(bg=BG_FRAME)

    tk.Label(signup_win, text="🖊 Create Account", font=("Arial", 22, "bold"),
             fg=FG_TEXT, bg=BG_FRAME).pack(pady=15)

    tk.Label(signup_win, text="Create your account to start using the sleep prediction features.",
             fg=FG_TEXT, bg=BG_FRAME, font=("Arial", 10)).pack(pady=(0,10))

    fields = ["Username:", "Email:", "Password:", "Confirm Password:"]
    entries = []
    for label in fields:
        tk.Label(signup_win, text=label, fg=FG_TEXT, bg=BG_FRAME,
                 font=("Arial", 12)).pack(anchor="w", padx=30, pady=(8, 0))
        ent = tk.Entry(signup_win, font=("Arial", 12), bg=ENTRY_BG)
        if "Password" in label:
            ent.config(show="*")
        ent.pack(padx=30, fill="x", pady=5)
        entries.append(ent)

    def submit_action():
        user, email, pwd, confirm = [e.get() for e in entries]
        if not all([user, email, pwd, confirm]):
            messagebox.showwarning("Missing Info", "All fields are required!")
        elif pwd != confirm:
            messagebox.showerror("Error", "Passwords must match!")
        else:
            messagebox.showinfo("Success", f"Account created for {user}!")
            signup_win.destroy()

    btn_frame = tk.Frame(signup_win, bg=BG_FRAME)
    btn_frame.pack(pady=25)

    tk.Button(btn_frame, text="Submit", bg=BTN_PRIMARY, fg="white",
              font=("Arial", 11, "bold"), width=12, command=submit_action).grid(row=0, column=0, padx=10)
    tk.Button(btn_frame, text="Clear", bg=BTN_SECONDARY, fg="white",
              font=("Arial", 11, "bold"), width=12,
              command=lambda: [e.delete(0, "end") for e in entries]).grid(row=0, column=1, padx=10)
    tk.Button(btn_frame, text="Close", bg=BTN_DANGER, fg="white",
              font=("Arial", 11, "bold"), width=12, command=signup_win.destroy).grid(row=0, column=2)

# ---------------- About Page ----------------
def open_about_page():
    about_win = tk.Toplevel(root)
    about_win.title("About")
    about_win.geometry("560x450")
    about_win.configure(bg=BG_FRAME)

    tk.Label(about_win, text="ℹ️ About Sleep Disorder Predictor", font=("Arial", 24, "bold"),
             fg=FG_TEXT, bg=BG_FRAME).pack(pady=15)

    about_text = (
    "Sleep is an essential biological process that supports both physical and mental health. "
    "When sleep is disrupted or inadequate, it can affect energy, mood, memory, and overall "
    "quality of life.\n\n"

    "Sleep disorders are a group of conditions that affect your ability to sleep well regularly. "
    "They can interfere with the quantity, quality, and timing of sleep and can cause excessive "
    "daytime tiredness or difficulty functioning normally. Sleep disorders range from common "
    "issues like short-term insomnia to chronic conditions that affect breathing, movement, "
    "and sleep-wake cycles. :contentReference[oaicite:1]{index=1}\n\n"

    "Common types of sleep disorders include:\n"
    "• Insomnia – Trouble falling or staying asleep.\n"
    "• Sleep Apnea – Breathing interruptions during sleep.\n"
    "• Restless Legs Syndrome – Uncomfortable urge to move the legs at night.\n"
    "• Narcolepsy – Sudden daytime sleep episodes.\n"
    "• Circadian Rhythm Disorders – Misaligned sleep-wake schedule. :contentReference[oaicite:2]{index=2}\n\n"

    "Symptoms may vary by type but often include:\n"
    "• Difficulty falling or staying asleep.\n"
    "• Daytime sleepiness or fatigue.\n"
    "• Loud snoring, gasping, or irregular breathing.\n"
    "• Leg movements or unusual sensations at night.\n"
    "• Mood changes, trouble concentrating, or impaired performance. :contentReference[oaicite:3]{index=3}\n\n"

    "Causes can include genetic factors, stress, mental health conditions (like anxiety or depression), "
    "medical conditions, shift work, and lifestyle habits such as irregular sleep schedules. :contentReference[oaicite:4]{index=4}\n\n"

    "If left untreated, sleep disorders can contribute to health issues including heart disease, "
    "diabetes, weight gain, weakened immunity, and mood disorders like depression or anxiety. :contentReference[oaicite:5]{index=5}\n\n"

    "Understanding your sleep patterns and seeking professional guidance when needed can help "
    "improve both your nightly rest and daily life."
)

    tk.Label(about_win, text=about_text, fg=FG_TEXT, bg=BG_FRAME,
             font=("Arial", 11), justify="left", wraplength=500).pack(padx=20, pady=10)

    tk.Button(about_win, text="Close", bg=BTN_DANGER, fg="white",
              font=("Arial", 12, "bold"), command=about_win.destroy).pack(pady=20)

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Sleep Disorder Prediction")
root.geometry("750x500")
root.configure(bg=BG_MAIN)

# Nav Frame
nav_frame = tk.Frame(root, bg=BG_MAIN)
nav_frame.pack(side="top", fill="x", pady=12)

tk.Button(nav_frame, text="Login", bg=BTN_SECONDARY, fg="white",
          font=("Arial", 11, "bold"), width=10, command=open_login_page).pack(side="right", padx=10)
tk.Button(nav_frame, text="Sign Up", bg=BTN_PRIMARY, fg="white",
          font=("Arial", 11, "bold"), width=10, command=open_signup_page).pack(side="right")
tk.Button(nav_frame, text="About", bg="#6B7280", fg="white",
          font=("Arial", 11, "bold"), width=10, command=open_about_page).pack(side="right", padx=10)

# Main Title
tk.Label(root, text="🛌 Sleep Disorder Prediction", font=("Arial", 32, "bold"),
         fg=FG_TEXT, bg=BG_MAIN).pack(pady=(50,10))

home_info = (
    "Welcome! This application helps you understand your sleep health more deeply.\n\n"
    "Sleep plays a crucial role in daily performance, emotional balance, "
    "and long-term health. Use this app to gain insights into your sleep "
    "patterns and learn about common sleep issues.\n\n"
    "Get started by logging in or signing up."
)

tk.Label(root, text=home_info, fg=FG_TEXT, bg=BG_MAIN,
         font=("Arial", 12), justify="center", wraplength=650).pack(pady=10)

tk.Label(root, text="Made with ❤️ for your wellbeing", font=("Arial", 10),
         fg=FG_TEXT, bg=BG_MAIN).pack(side="bottom", pady=15)

root.mainloop()


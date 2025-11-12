import tkinter as tk
from tkinter import messagebox

def open_calculator():
    login_window.destroy()
    def calculate_bricks():
        try:
            wl = float(entry_length.get())
            wh = float(entry_height.get())
            bl = float(entry_brick_length.get())
            bh = float(entry_brick_height.get())
            result = int((wl * wh) / (bl * bh))
            result_label.config(text=f"Bricks Required: {result}")
        except:
            messagebox.showerror("Error", "Enter valid numbers")

    calc = tk.Tk()
    calc.title("Brick Calculator")

    tk.Label(calc, text="Wall Length:").grid(row=0, column=0)
    entry_length = tk.Entry(calc)
    entry_length.grid(row=0, column=1)

    tk.Label(calc, text="Wall Height:").grid(row=1, column=0)
    entry_height = tk.Entry(calc)
    entry_height.grid(row=1, column=1)

    tk.Label(calc, text="Brick Length:").grid(row=2, column=0)
    entry_brick_length = tk.Entry(calc)
    entry_brick_length.grid(row=2, column=1)

    tk.Label(calc, text="Brick Height:").grid(row=3, column=0)
    entry_brick_height = tk.Entry(calc)
    entry_brick_height.grid(row=3, column=1)

    tk.Button(calc, text="Calculate", command=calculate_bricks).grid(row=4, column=0, columnspan=2)
    result_label = tk.Label(calc, text="")
    result_label.grid(row=5, column=0, columnspan=2)

    calc.mainloop()

def validate_login():
    if username.get() == "admin" and password.get() == "1234":
        open_calculator()
    else:
        messagebox.showerror("Login Failed", "Invalid credentials")

login_window = tk.Tk()
login_window.title("Login")

tk.Label(login_window, text="Username:").grid(row=0, column=0)
username = tk.Entry(login_window)
username.grid(row=0, column=1)

tk.Label(login_window, text="Password:").grid(row=1, column=0)
password = tk.Entry(login_window, show="*")
password.grid(row=1, column=1)

tk.Button(login_window, text="Login", command=validate_login).grid(row=2, column=0, columnspan=2)

login_window.mainloop()
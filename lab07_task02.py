import tkinter as tk

def on_button_click():
    user_input = entry.get()
    print(f"You entered: {user_input}")

root = tk.Tk()
root.title("Entry and Button Example")

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

button = tk.Button(root, text="Submit", command=on_button_click)
button.pack(pady=10)

root.mainloop()
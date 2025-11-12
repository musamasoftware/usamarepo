import tkinter as tk

window = tk.Tk()
window.title("Activity 5: Pack Layout")

# Create label and button
label = tk.Label(window, text="Welcome to Tkinter!", bg="yellow", font=("Arial", 14))
button = tk.Button(window, text="Click Me", bg="blue", fg="white")

# Arrange using pack()
label.pack(side=tk.TOP, fill=tk.X, pady=10)
button.pack(side=tk.BOTTOM, pady=10)

window.mainloop()

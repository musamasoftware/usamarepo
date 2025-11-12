import tkinter as tk
root=tk.Tk()
root.title("Basic Tkinter App")
root.geometry("300x200")
label=tk.Label(root,text="Hello, Tkinter!",font=("Arial",14))
label.pack()
button=tk.Button(root,text="Click Me",command=lambda:label.config(text="Button CLicked!"))
button.pack()
root.mainloop()
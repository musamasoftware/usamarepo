import tkinter as tk
root=tk.Tk()
root.title("My First Application")
root.geometry("600x400")
label1=tk.Label(root,text="Task 01!", font=("montserrat",18,"bold"),fg="red", bg="yellow")
label1.pack()

button1=tk.Button(root,text="Click Me", font=("Cascadia" , 12), fg="black", bg="blue", command=lambda:label1.config(text="Task 01 Completed!"))
button1.pack()

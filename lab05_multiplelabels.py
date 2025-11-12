import tkinter as tk
window = tk.Tk()
window.title("Multiple Labels Example")

label1=tk.Label(window,text="Welcome to Tkinter!", font=("Arial",18,"bold"),fg="red")
label1.pack()

label2=tk.Label(window,text="Learning GUI Development", font = ("Verdana", 14,"italic"),fg="green")
label2.pack()

label3=tk.Label(window,text="Experimenting with labels", font=("Courier" , 12), fg="blue", bg="lightgray")
label3.pack()
window.mainloop()
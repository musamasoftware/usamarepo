import tkinter as tk
root=tk.Tk()
root.title("My First Application")
root.geometry("600x400")
label1=tk.Label(root,text="Task 01!", font=("montserrat",18,"bold"),fg="red", bg="yellow")
label1.pack()

label2=tk.Label(root,text="Task 02!", font = ("arial", 14,"italic"),fg="green",bg="purple" )
label2.pack()

label3=tk.Label(root,text="Task 03!", font=("cascadia" , 8), fg="blue", bg="lightgray")
label3.pack()

button1=tk.Button(root,text="Click Me", font=("Cascadia" , 12), fg="black", bg="blue", command=lambda:label1.config(text="Task 01 Completed!"))
button1.pack()

button2=tk.Button(root,text="Click Me", font=("Akira Expanded" , 12), fg="green", bg="purple", command=lambda:label2.config(text="Task 02 Completed!"))
button2.pack()

button3=tk.Button(root,text="Click Me", font=("Courier" , 8), fg="purple", bg="green", command=lambda:label3.config(text="Task 03 Completed!"))
button3.pack()


root.mainloop() 
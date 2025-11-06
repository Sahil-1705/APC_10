import tkinter as tk

root = tk.Tk()
root.title("Tkinter Test")
root.geometry("300x200")

label = tk.Label(root, text="Hello!", font=("Arial", 16))
label.pack(pady=20)

root.mainloop()

import tkinter as tk
from tkinter import messagebox

def login():
    username = entry_username.get()
    password = entry_password.get()

    
    if username == "kavish_k18" and password == "Kavish0610@":
        messagebox.showinfo("Login Success", "Welcome " + username)
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")

root = tk.Tk()
root.title("insta login")
root.geometry("400x200")


tk.Label(root, text="Username").pack(pady=5)
entry_username = tk.Entry(root)
entry_username.pack()

tk.Label(root, text="Password").pack(pady=5)
entry_password = tk.Entry(root, show="*")  
entry_password.pack()


tk.Button(root, text="Login", command=login).pack(pady=15)

root.mainloop()
from tkinter import *
from tkinter import messagebox

def confirm_exit(root):
    confirm = messagebox.askyesno("Exit", "Are you sure you want to exit?")
    if confirm:
        root.destroy()


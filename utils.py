

#Utility functions for Smart File Organizer.

from tkinter import filedialog
from tkinter import messagebox


def select_folder(): #* return selected folder path or empty string
    return filedialog.askdirectory()


def show_error(message): # display error message if exist
    messagebox.showerror(
        "Error",
        message
    )


def show_success(message): #! if no error present
    messagebox.showinfo(
        "Success",
        message)
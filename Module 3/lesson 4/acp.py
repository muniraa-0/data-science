from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Personal bio form")
window.geometry("400x400")
title = Label(window, text="Personal Bio Form", fg = "white", bg = "blue", width=40)
title.grid(row=0, column=0, columnspan=2,padx=10, pady=10)

name = Label(window, text="Name:", fg = "black", bg = "white")
name.grid(row=1, column=0, padx=10, pady=5)
name_entry = Entry(window, fg = "blue", bg  = "cyan", width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

bio = Label(window, text="Bio:", fg = "black", bg = "white")
bio.grid(row=2, column=0, padx=10, pady=5)
bio_entry = Entry(window, fg = "blue", bg  = "cyan", width=25)
bio_entry.grid(row=2, column=1, padx=10, pady=5)
def show_bio():
    user_name = name_entry.get()
    user_bio = bio_entry.get()

    bio_info = f"Name: {user_name}\nBio: {user_bio}"
    messagebox.showinfo("Personal Bio", bio_info)

submit = Button(window, text="Show my bio", fg = "white", bg = "blue",width=20, command=show_bio)
submit.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()

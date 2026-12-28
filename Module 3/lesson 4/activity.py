from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("My profile card")
window.geometry("400x400")

title = Label(window, text="My Profile Card", fg = "white", bg = "purple", width=40)
title.grid(row=0, column=0, columnspan=2,padx=10, pady=10)

name = Label(window, text="Name:", fg = "black", bg = "white")
name.grid(row=1, column=0, padx=10, pady=5)
name_entry = Entry(window, fg = "blue", bg  = "cyan", width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

hobby = Label(window, text="Hobby:", fg = "black", bg = "white")
hobby.grid(row=2, column=0, padx=10, pady=5)
hobby_entry = Entry(window, fg = "blue", bg  = "cyan", width=25)
hobby_entry.grid(row=2, column=1, padx=10, pady=5)
about_frame = Frame(window, relief=RAISED, borderwidth=3)
about_frame.grid(row=3, column=0, columnspan=2, padx=10, pady=5)

about = Label(about_frame, text="About Me:")
about.pack()
about_text = Text(about_frame, fg = "blue", bg  = "cyan", width=40, height=4)
about_text.pack()

def show_card():
    user_name = name_entry.get()
    user_hobby = hobby_entry.get()
    user_about = about_text.get("1.0", END).strip()

    card_info = f"Name: {user_name}\nHobby: {user_hobby}\nAbout Me: {user_about}"
    messagebox.showinfo("Profile Card", card_info)

submit = Button(window, text="Show my card", fg = "white", bg = "purple",width=20, command=show_card)
submit.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()
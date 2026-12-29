from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title("Cute cat")
window.geometry("400x400")

title = Label(window, text="Cute cat", fg="white", bg="blue", width=40)
title.pack(pady=10)

# Make sure 'cat.jpg' is in the same folder as this script
img_file = Image.open("cat.jpg")
img_file = img_file.resize((200, 180))
photo = ImageTk.PhotoImage(img_file)

pic = Label(window, image=photo)
pic.pack(pady=10)

def show_msg():
    messagebox.showinfo("Cute cat", "This is a cute cat!")

msg_btn = Button(window, text="Show message", fg="white", bg="blue", width=20, command=show_msg)
msg_btn.pack(pady=5)

def show_details():
    top = Toplevel()
    top.title("Cat details")
    top.geometry("250x200")
    
    info = Label(top, text="This is a cute cat.\nIt is very friendly and loves to play.", fg="black", bg="white")
    info.pack(pady=10)
    
    place = Label(top, text="Place: Home", fg="black", bg="white")
    place.pack()

details_btn = Button(window, text="Show details", fg="white", bg="blue", width=20, command=show_details)
details_btn.pack(pady=5)

window.mainloop()

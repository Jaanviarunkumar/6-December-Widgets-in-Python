from tkinter import *
from datetime import date

window=Tk()
window.title("Getting Started With Widgets")
window.geometry("400x300")

label1=Label(text="Hey there!",fg="white", bg="#072F5F",height=1, width=300)

label2=Label(text="Full Name", bg="#3895D3")
name_entry=Entry()
text_box=Text(height=3)

def display():
    name=name_entry.get()
    global message
    message="Hello "+name+"!"
    greet="Today's date is "+str(date.today())
    text_box.insert(END, message+"\n"+greet)

button1=Button(text="Click Me!", command=display, height=1, bg="#1261A0", fg="white")

label1.pack()
label2.pack()
name_entry.pack()
text_box.pack()
button1.pack()
window.mainloop()
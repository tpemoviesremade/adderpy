# adder for python by tpemoviesremade
# made because i dont have macos
# fixed by github copilot
from tkinter import *

a = 0
w = Tk()
w.title('Adder')

def addnum():
    global a
    print("adding!")
    a = a + 1
    display_area.config(text=a, fg="black", bg="white")

button1 = Button(w, text="Add", command=addnum)
button1.pack()

display_area = Label(w, text="0")
display_area.pack()

w.mainloop()

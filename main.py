from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("main")

def topwindow():
    top = Toplevel()
    top.geometry("200x150")
    top.title("top")
    l2 = Label(top, text="This is a top window")
    l2.pack()

    top.mainloop()

l = Label(root, text="This is the root window")
button = Button(root, text="Click Here To Open Another Window", command=topwindow)
l.pack()
button.pack()
root.mainloop()
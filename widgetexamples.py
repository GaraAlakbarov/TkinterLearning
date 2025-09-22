from tkinter import *

window = Tk()
window.title("Hello Hackers")
window.minsize(width=600,height=600)
window.config(padx=20,pady=20)

label = Label(text="hi hackers")
label.config(bg="green")
label.config(fg="black")
label.config(padx=10,pady=10)
label.pack()

def button_clicked():
    print("button click")
    print(text.get("1.0",END))

button = Button(text="button",command=button_clicked)
button.config(padx=10,pady=10)
button.pack()

entry = Entry(width=20)
entry.pack()

text = Text(width=30)
text.pack()


def scale_selected(value):
    print(value)
scale = Scale(from_=0,to=50,command=scale_selected)
scale.pack()

def spinbox_selected():
    print(spinbox.get())
spinbox = Spinbox(from_=0,to=50,command=spinbox_selected)
spinbox.pack()

def checkbutton_selected():
    print(check_state.get())

check_state = IntVar()
checkbutton = Checkbutton(text="select",variable=check_state,command=checkbutton_selected())
checkbutton.pack()


def radiobutton_selected():
    print(radiobutton_state.get())
radiobutton_state = IntVar()
radiobutton = Radiobutton(text="1. option",value=10,variable=radiobutton_state,command=radiobutton_selected)
radiobutton_2 =Radiobutton(text="2. option",value=20,variable=radiobutton_state,command=radiobutton_selected)
radiobutton.pack()
radiobutton_2.pack()

def listbox_selected(event):
    print(listbox.get(listbox.curselection()))
listbox = Listbox()
name_list = ["Gara","Omer","Atıl"]
for i in range(len(name_list)):
    listbox.insert(i,name_list[i])
listbox.bind('<<ListboxSelect>>',listbox_selected)
listbox.pack()


window.mainloop()

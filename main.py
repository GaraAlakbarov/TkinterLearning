import tkinter
#window
window = tkinter.Tk()
window.title("Hi Hackers")
window.minsize(width=500,height=500)

def click_button():
    user_input = my_entry.get()
    print(user_input)

#label
my_label = tkinter.Label(text="this is a blog for hacker")
#my_label.config(background="black",foreground="green")
#my_label.pack()
#my_label.place(x=0,y=0)
my_label.grid(row=0,column=0)

#button
my_button = tkinter.Button(text="This is button",command=click_button)
#my_button.pack()
#my_button.place(x=250-59,y=250-14)
#my_button.update()
#print(my_button.winfo_width())
#print(my_button.winfo_height())
my_button.grid(row=1,column=1)

#entry
my_entry = tkinter.Entry(width=20,bg="green",foreground="black")
#my_entry.pack()
#my_entry.place(x=300,y=200)
my_entry.grid(row=0,column=2)



window.mainloop()

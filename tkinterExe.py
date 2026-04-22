import tkinter
from tkinter import Entry

def button_clicked():
    miles = round( float(input.get()) * 0.621371,2)
    print(miles)
    my_label.config(text=f"{miles}")
    print("clicked the button")

window = tkinter.Tk()
window.title("My First GUI Program")
window.minsize(width=500,height=300)

my_label = tkinter.Label(text="I am a label",font=("Arial",24,"bold"))
my_label.grid(column=0,row=0)

new_button = tkinter.Button(text="New Button")
new_button.grid(column=2,row=0)

button = tkinter.Button(text="Calculate",command=button_clicked)
# button.pack()
button.grid(column=1,row=1)

input = Entry(width=10)
# input.pack()
input.grid(column=2,row=2)





window.mainloop()


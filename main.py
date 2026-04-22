import tkinter
from tkinter import Entry

def calculate():
    to_miles = round(int(input_text.get()) * 0.621371)
    miles_value.config(text=to_miles)


window = tkinter.Tk()
window.title("My First GUI Program")
window.minsize(width=300,height=150)


miles_value = tkinter.Label(text="0")
miles_value.grid(column=1,row=0)

miles_text = tkinter.Label(text="Miles")
miles_text.grid(column=2,row=0)


is_equal_text = tkinter.Label(text="is equal t0")
is_equal_text.grid(column=0,row=1)

input_text = Entry()
input_text.grid(column=1,row=1)

km_text = tkinter.Label(text="km")
km_text.grid(column=1,row=1)

button = tkinter.Button(text="Calculate",command=calculate)
button.grid(column=1,row=2)

window.mainloop()


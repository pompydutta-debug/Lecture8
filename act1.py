from tkinter import *

root=Tk()

root.title("Login App")
root.geometry("400x400")

frame=Frame(master=root, height=200,width=320, bg="#0cba15")

lbl1=Label(frame,text="Full Name",bg="#dc0b0b",fg="white")

lbl2=Label(frame,text="Email ID",bg="#dc0b0b",fg="white")

lbl3=Label(frame,text="Enter Password",bg="#dc0b0b",fg="white")

name_entry=Entry(frame)
email_entry=Entry(frame)
pass_entry=Entry(frame,show="*")

def display():
    name=name_entry.get()
    greet="Hey "+name
    message="\nCongrats for your new account"
    textbox.insert(END,greet)
    textbox.insert(END,message)

textbox=Text(bg="#BEBEBE",fg="black")

btn=Button(text="Creat Account",command=display,bg="#15FF00")

frame.place(x=20,y=0)
lbl1.place(x=20,y=20)
name_entry.place(x=150,y=20)
lbl2.place(x=20,y=80)
email_entry.place(x=150,y=80)
lbl3.place(x=20,y=140)
pass_entry.place(x=150,y=140)
btn.place(x=130,y=210)
textbox.place(y=250)

root.mainloop()
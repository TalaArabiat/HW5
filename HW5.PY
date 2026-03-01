from tkinter import *
from tkinter import messagebox


main= Tk()
main.title("Login")
main.geometry("300x200")
def chickpass():
    if passEntry.get() != "123" :
        messagebox.showerror("Erorr",
                        "the pass is incorrect ")
    else :
        lbl.config(text="good login")
def chick ():
    if nameEntry.get() != "admin" :
        messagebox.showerror("Erorr",
                        "the username is incorrect ")
    chickpass()
        
namelabel=Label(main,text="Username ",font=5)
namelabel.pack(pady=10)
nameEntry= Entry(main)
nameEntry.pack()


passlabel=Label(main,text="Password ",font=5)
passlabel.pack()
passEntry= Entry(main,show="*")
passEntry.pack()

btn=Button(main,text="Login",font=10,command=chick)
btn.pack(pady=10)

lbl=Label(main,text="")
lbl.pack()
main.mainloop()

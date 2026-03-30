from tkinter import *
import tkinter.font as tkFont

root=Tk()
root.title("plc")
root.geometry("500x500")
root.config(bg="#FFFFFF")

root.tk.call("font", "create", "S", "-family", "S", "-size", "20")
S_big = tkFont.Font(family="S", size=20)
S_small = tkFont.Font(family="S", size=12)

titl=Label(root,text="pass lenght checkr",font="Courier",fg="#603600",bg="#FFFFFF")
titl.pack(pady=10)

lbl=Label(root,text="▽type the password below ▽",font="Courier",fg="#603600",bg="#FFFFFF")
lbl.pack(pady=10)

etry=Entry(root,justify="center",font="Courier",fg="#FFFFFF",bg="#603600",show="*")
etry.pack(pady=10)

def plc():

    enry=etry.get()
    if enry=="orange":
        root3=Toplevel(root)
        root3.title("naman")
        root3.geometry("300x300")
        root3.config(bg="#603600")

        lebl=Label(root3,text="welcome Naman",font=S_big,fg="#FFFFFF",bg="#603600")
        lebl.pack(pady=10)

        mainloop()
    else:
        el=len(enry)
        ress=""

        if el>=10:
            ress="great password"
        elif el<=9 and el>=6:
            ress="good password"
        elif el<=5 and el>=3:
            ress="increse the lenght of this password by a bit"
        else:
            ress="increse the lenght of this password by a lot"

        root2=Toplevel(root)
        root2.title("result")
        root2.geometry("300x300")
        root2.config(bg="#FFFFFF")

    res=Label(root2,text=ress,font="Courier",fg="#603600",bg="#FFFFFF")
    res.pack(pady=10)

    mainloop()

dcb=Button(root,text="calculat",font="Courier",fg="#FFFFFF",bg="#603600",justify="center",command=plc)
dcb.pack(pady=10)

mainloop()
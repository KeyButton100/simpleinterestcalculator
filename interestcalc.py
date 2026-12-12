from tkinter import *
import time
from tkinter import messagebox
from tkinter.ttk import *
root=Tk()
root.geometry("400x340")
root.title("Simple Interest Calculator")
Label(root, text="Calculate interest.").pack(pady=10)
Label(root, text="Principle Amount:").place(x=20, y=50)
Label(root, text="Rate of Interest:").place(x=20, y=120)
Label(root, text="Time to Invest:").place(x=20, y=190)
def check(key):
    return key.isdigit() or key==""
vcmd=root.register(check)


p=Entry(root, validate= "key", validatecommand=(vcmd, "%P"))
p.place(x=120, y=50)
r=Entry(root, validate= "key", validatecommand=(vcmd, "%P"))
r.place(x=120, y=120)
t=Entry(root, validate= "key", validatecommand=(vcmd, "%P"))
t.place(x=120, y=190)
def calculateSI():
    print(p.get())
    P=float(p.get())
    R=float(r.get())
    T=float(t.get())
    if P and R and T:
        Interest=((P*R*T)/100)
        messagebox.showinfo("Simple Interest", f"Your interest is {Interest}")
    else:
        messagebox.showerror("Simple Interest", "Missing Info!")
Button(root, text="See Results", command=calculateSI).place(x=140, y=260)
root.mainloop()
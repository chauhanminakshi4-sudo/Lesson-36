from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Denomination Counter")
root.geometry("500x300")
root.config(bg="lightblue")

Label(root, text="Welcome to Denomination Counter!",
      bg="lightblue").pack(pady=30)

def topwin():
    top = Toplevel(root)
    top.title("Demominations Calculator")
    top.geometry("400x300")
    top.config(bg="lightgrey")

    Label(top, text="Enter Total Amount").pack(pady=5)
    entry = Entry(top)
    entry.pack()

    entries = []
    for note in [2000, 500, 100]:
            Label(top, text=str(note)).pack()
            e = Entry(top)
            e.pack()
            entries.append(e)

    def calculator():
          try:
                amount = int(entry.get())
                for note, e in zip([2000, 500, 100], entries):
                      e.delete(0, END)
                      e.insert(0, amount // note)
                      amount %= note
          except ValueError:
                messagebox.showerror("Error", "Enter a valid amount!")

    Button(top, text="Calculate", command=calculator,
           bg="brown", fg="white").pack(pady=15)

def msg():
      if messagebox.askyesno("Alert", "Calculate denomination count?"):
            topwin()

Button(root, text="Let's get started!", command=msg,
       bg="brown", fg="white").pack(pady=20)

root.mainloop()
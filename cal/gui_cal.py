import tkinter as tk
import math
import numpy as np

# ---------- Basic Functions ----------
def click(val):
    entry.insert(tk.END, val)

def clear():
    entry.delete(0, tk.END)

def wink():
    eye_label.config(text="😉")
    root.after(500, lambda: eye_label.config(text="👀"))

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
        wink()
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def safe():
    try:
        return float(entry.get())
    except:
        return None

def sin():
    v = safe()
    if v is not None:
        entry.delete(0, tk.END)
        entry.insert(0, round(math.sin(v), 4))
        wink()

def cos():
    v = safe()
    if v is not None:
        entry.delete(0, tk.END)
        entry.insert(0, round(math.cos(v), 4))
        wink()

def log():
    v = safe()
    if v and v > 0:
        entry.delete(0, tk.END)
        entry.insert(0, round(math.log(v), 4))
        wink()

def sqrt():
    v = safe()
    if v and v >= 0:
        entry.delete(0, tk.END)
        entry.insert(0, round(math.sqrt(v), 4))
        wink()

def power():
    v = safe()
    if v is not None:
        entry.delete(0, tk.END)
        entry.insert(0, v**2)
        wink()

# ---------- Matrix Window ----------
def matrix_window():
    win = tk.Toplevel(root)
    win.title("3x3 Matrix")
    win.geometry("350x400")
    win.config(bg="#FFFFF0")

    entries_A, entries_B = [], []

    tk.Label(win, text="Matrix A", bg="#FFFFF0").pack()
    frameA = tk.Frame(win)
    frameA.pack()

    for i in range(3):
        row = []
        for j in range(3):
            e = tk.Entry(frameA, width=5)
            e.grid(row=i, column=j)
            row.append(e)
        entries_A.append(row)

    tk.Label(win, text="Matrix B", bg="#FFFFF0").pack()
    frameB = tk.Frame(win)
    frameB.pack()

    for i in range(3):
        row = []
        for j in range(3):
            e = tk.Entry(frameB, width=5)
            e.grid(row=i, column=j)
            row.append(e)
        entries_B.append(row)

    result = tk.Label(win, text="", bg="#FFFFF0")
    result.pack(pady=10)

    def get_matrix(entries):
        return np.array([[float(e.get()) for e in row] for row in entries])

    def add():
        try:
            result.config(text=str(get_matrix(entries_A) + get_matrix(entries_B)))
        except:
            result.config(text="Error")

    def multiply():
        try:
            result.config(text=str(np.dot(get_matrix(entries_A), get_matrix(entries_B))))
        except:
            result.config(text="Error")

    def determinant():
        try:
            result.config(text="Det A = " + str(np.linalg.det(get_matrix(entries_A))))
        except:
            result.config(text="Error")

    tk.Button(win, text="Add", command=add).pack()
    tk.Button(win, text="Multiply", command=multiply).pack()
    tk.Button(win, text="Determinant", command=determinant).pack()

# ---------- Transcendental ----------
def transcendental_window():
    win = tk.Toplevel(root)
    win.title("Solver")
    win.geometry("300x300")
    win.config(bg="#FFFFF0")

    tk.Label(win, text="Enter equation (use x)", bg="#FFFFF0").pack()
    eq = tk.Entry(win)
    eq.pack()

    tk.Label(win, text="Initial Guess", bg="#FFFFF0").pack()
    x0 = tk.Entry(win)
    x0.pack()

    result = tk.Label(win, text="", bg="#FFFFF0")
    result.pack(pady=10)

    def solve():
        try:
            expr = eq.get()
            x = float(x0.get())

            def f(x):
                return eval(expr)

            def df(x):
                h = 1e-5
                return (f(x + h) - f(x)) / h

            for i in range(10):
                x = x - f(x)/df(x)

            result.config(text="Root: " + str(round(x, 5)))
        except:
            result.config(text="Error")

    tk.Button(win, text="Solve", command=solve).pack()

# ---------- Error Analysis ----------
def error_analysis():
    win = tk.Toplevel(root)
    win.title("Error Analysis")
    win.geometry("300x220")
    win.config(bg="#FFFFF0")

    tk.Label(win, text="True Value", bg="#FFFFF0").pack()
    t = tk.Entry(win)
    t.pack()

    tk.Label(win, text="Approx Value", bg="#FFFFF0").pack()
    a = tk.Entry(win)
    a.pack()

    res = tk.Label(win, text="", bg="#FFFFF0")
    res.pack(pady=10)

    def calc():
        try:
            tv = float(t.get())
            av = float(a.get())
            abs_e = abs(tv - av)
            rel_e = abs_e / tv
            per = rel_e * 100
            res.config(text=f"Abs: {abs_e}\nRel: {rel_e}\n%: {per:.2f}")
        except:
            res.config(text="Invalid")

    tk.Button(win, text="Calculate", command=calc).pack()

# ---------- UI ----------
root = tk.Tk()
root.title("Cute Calculator 💜")
root.geometry("420x700")
root.config(bg="#FFFFF0")

eye_label = tk.Label(root, text="👀", font=("Arial", 34), bg="#FFFFF0")
eye_label.pack(pady=10)

card = tk.Frame(root, bg="#3b0066")
card.place(relx=0.5, rely=0.5, anchor="center", width=350, height=500)

entry = tk.Entry(card, font=("Arial", 20), bd=5, justify="right")
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

for i in range(6):
    card.rowconfigure(i, weight=1)
for j in range(4):
    card.columnconfigure(j, weight=1)

def btn(text, cmd):
    return tk.Button(card, text=text, command=cmd)

nums = [('7',1,0),('8',1,1),('9',1,2),
        ('4',2,0),('5',2,1),('6',2,2),
        ('1',3,0),('2',3,1),('3',3,2),
        ('0',4,0),('.',4,1)]

for (t,r,c) in nums:
    btn(t, lambda x=t: click(x)).grid(row=r, column=c, sticky="nsew")

ops = [('/',1),('*',2),('-',3),('+',4)]
for (t,r) in ops:
    btn(t, lambda x=t: click(x)).grid(row=r, column=3, sticky="nsew")

btn("=", calculate).grid(row=4, column=2, sticky="nsew")
btn("C", clear).grid(row=5, column=0, sticky="nsew")
btn("√", sqrt).grid(row=5, column=1, sticky="nsew")
btn("x²", power).grid(row=5, column=2, sticky="nsew")

tk.Button(root, text="Error Analysis 📊", bg="#6a0dad", fg="white",
          command=error_analysis).pack(fill="x", padx=20, pady=5)

tk.Button(root, text="Matrix 3x3 🔢", bg="#6a0dad", fg="white",
          command=matrix_window).pack(fill="x", padx=20, pady=5)

tk.Button(root, text="Solve Equation 📈", bg="#6a0dad", fg="white",
          command=transcendental_window).pack(fill="x", padx=20, pady=5)

root.mainloop()
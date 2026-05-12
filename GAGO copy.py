from tkinter import *
window = Tk()
window.geometry("600x800")
window.title("Расчет стоимости товара")
summa = 0
window.configure(bg="#1e1e2f")







def pro():
    global summa
    entervan = int(enter1.get())
    entertwo = int(enter2.get())
    summa = entervan + entervan * (entertwo / 100)
    summa = round(summa, 1)
    enter3["text"] = f"Итоговая цена:{summa}"



a = Label(window, text = "Расчет стоимости товара",
    font=("arial", 18),
    bg="#1e1e2f",
    fg="white")
a.grid(row = 1, column = 2,columnspan=2)

label1 = Label(window, text = "цена товара",
    font=("arial", 12),
    bg="#1e1e2f",
    fg="white")
label1.grid(row = 3, column = 1)

enter1 = Entry(window,
    font=("arial", 12),
    width=20,
    bg="#1e1e2f",
    fg="white")
enter1.grid(row = 3, column = 2)

label2 = Label(window, text = "налог %",
    font=("arial", 12),
    width=20,
    bg="#1e1e2f",
    fg="white")
label2.grid(row = 5, column = 1)

enter2 = Entry(window,
    font=("arial", 12),
    width=20,
    bg="#1e1e2f",
    fg="white")
enter2.grid(row = 5, column = 2)

enter3 = Label(window, text = summa,
    font=("arial", 14),
    width=20,
    bg="#1e1e2f",
    fg="#1df500")
enter3.grid(row = 6, column = 2)



knopka = Button(window, text = "рассчитать", command = pro,font=
    ("arial", 12),
    width=20,
    bg="#1e242f",
    fg="white")
knopka.grid(row = 8, column = 2)












window.mainloop()
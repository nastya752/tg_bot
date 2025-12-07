from tkinter import *
cant = Tk()
cant.title("Полотно длямалювання")
cant.geometry()
cant.resizable(False, False)
can = Canvas(width=400, height=500, bg='light blue')
can.pack()
can.create_line(100, 180, 100, 60, fill='green',
width=5, arrow=LAST, dash=(10,2),
activefill='lightgreen',arrowshape="10 20 10")
cant.mainloop()
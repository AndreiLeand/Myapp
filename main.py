from tkinter import Tk
from login import LoginPage

window = Tk()
window.title("Account System")
window.geometry("400x300")
window.resizable(True,True)

LoginPage(window)

window.mainloop()
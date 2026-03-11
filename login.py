from tkinter import *
from tkinter import messagebox
from database import validate_user, register_user
from dashboard import open_dashboard


class LoginPage:

    def __init__(self, window):

        self.window = window

        frame = Frame(window)
        frame.pack(pady=50)

        Label(frame, text="Username").grid(row=0, column=0)
        self.username = Entry(frame)
        self.username.grid(row=0, column=1)

        Label(frame, text="Password").grid(row=1, column=0)
        self.password = Entry(frame, show="*")
        self.password.grid(row=1, column=1)

        Button(frame, text="Login", command=self.login).grid(row=2, columnspan=2)
        Button(frame, text="Register", command=self.register).grid(row=3, columnspan=2)

    def login(self):

        user = self.username.get()
        pwd = self.password.get()

        if validate_user(user, pwd):
            messagebox.showinfo("Success", "Login Successful")
            open_dashboard(self.window)

        else:
            messagebox.showerror("Error", "Invalid Login")

    def register(self):

        user = self.username.get()
        pwd = self.password.get()

        register_user(user, pwd)

        messagebox.showinfo("Success", "Account Created")
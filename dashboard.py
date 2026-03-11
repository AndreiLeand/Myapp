from tkinter import *
from tkinter import ttk

def open_dashboard(window, cursor):

    dash = Toplevel(window)
    dash.title("Dashboard")
    dash.geometry("700x400")

    menubar = Menu(dash)

    filemenu = Menu(menubar, tearoff=0)
    filemenu.add_command(label="Logout", command=dash.destroy)
    filemenu.add_command(label="Exit", command=window.destroy)

    menubar.add_cascade(label="File", menu=filemenu)

    dash.config(menu=menubar)

    notebook = ttk.Notebook(dash)
    notebook.pack(fill="both", expand=True)

    home_tab = Frame(notebook)
    notebook.add(home_tab,text="Home")

    Label(home_tab,text="Welcome to Dashboard",font=("Arial",16)).pack(pady=30)

    users_tab = Frame(notebook)
    notebook.add(users_tab,text="Users")

    table = ttk.Treeview(users_tab,columns=("Username","Password"),show="headings")

    table.heading("Username",text="Username")
    table.heading("Password",text="Password")

    table.pack(fill="both",expand=True)

    cursor.execute("SELECT * FROM users")

    for row in cursor.fetchall():
        table.insert("",END,values=row)
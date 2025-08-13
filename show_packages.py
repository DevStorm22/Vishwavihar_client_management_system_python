from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from mysql.connector import *

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

# Show Packages Window
show_packages_window = Tk()
show_packages_window.geometry("1000x360+280+150")
show_packages_window.title("Show packages window")
icon = PhotoImage(file = "icon.png")
show_packages_window.iconphoto(True, icon)
show_packages_window.config(background = "#1AAAE9")

# Packages Window heading
show_packages_window_heading = Label(show_packages_window, text = "Packages details", fg = "white", bg = "#1AAAE9", font = ("Nunito", 30))
show_packages_window_heading.grid(row = 1, column = 0)

# Treeview
tree = ttk.Treeview(show_packages_window)
tree["show"] = "headings"
tree["columns"] = ('Package ID', 'Package Name', 'Package Destination from', 'Package Destination to', 'Number of days')
tree.heading('Package ID', text = 'Package ID', anchor = CENTER)
tree.heading('Package Name', text = 'Package Name')
tree.heading('Package Destination from', text = 'Package Destination from')
tree.heading('Package Destination to', text = 'Package Destination to')
tree.heading('Number of days', text = 'Number of days')

# Treeview style
style = ttk.Style()
style.configure("Treeview", fieldbackground = "#1AAAE9", background = "#1AAAE9", foreground = "black", rowheight = 25, font = ("Nunito", 12))
style.configure("Treeview.Heading", background = "#1AAAE9", foreground = "black", rowheight = 35, font = ("Nunito", 13))

# Data section query
cursor.execute("select * from packages")

# Data display
for r in cursor:
    P_ID = r[0]
    P_N = r[1]
    P_D_F = r[2]
    P_D_T = r[3]
    N_O_D = r[4]
    data = (P_ID, P_N, P_D_F, P_D_T, N_O_D)
    tree.insert(parent = "", index = 0, values = data)

# Treeview geometry
tree.grid(row = 2, column = 0)

# Show Packages Window main loop termination
show_packages_window.mainloop()
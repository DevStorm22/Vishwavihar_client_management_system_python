from tkinter import *
from tkinter import messagebox
from datetime import *
from mysql.connector import *
from tkinter import ttk
from tkcalendar import *

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

# Show enquiry window
show_enquiry_window = Tk()
show_enquiry_window.title("Show enquiry window")
show_enquiry_window.geometry("1550x800+0+0")
icon = PhotoImage(file = "icon.png")
show_enquiry_window.iconphoto(True, icon)
show_enquiry_window.config(background = "#1AAAE9")

# Packages Window heading
show_enquiry_window_heading = Label(show_enquiry_window, text = "Enquiry details", fg = "white", bg = "#1AAAE9", font = ("Nunito", 30))
show_enquiry_window_heading.grid(row = 1, column = 0)

# Treeview
tree = ttk.Treeview(show_enquiry_window)
tree["show"] = "headings"
tree["columns"] = ('ID', 'Name', 'Contact', 'Email', 'Address', 'Passengers', 'Rooms', 'Ticket Type', 'Package', 'Tour Type', 'Package Category', 'Tour Date', 'Meal', 'Ticket Book', 'Budget')
tree.heading('ID', text = 'ID')
tree.heading('Name', text = 'Name')
tree.heading('Contact', text = 'Contact')
tree.heading('Email', text = 'Email')
tree.heading('Address', text = 'Address')
tree.heading('Passengers', text = 'Passengers')
tree.heading('Rooms', text = 'Rooms')
tree.heading('Ticket Type', text = 'Ticket Type')
tree.heading('Package', text = 'Package')
tree.heading('Tour Type', text = 'Tour Type')
tree.heading('Package Category', text = 'Package Category')
tree.heading('Tour Date', text = 'Tour Date')
tree.heading('Meal', text = 'Meal')
tree.heading('Ticket Book', text = 'Ticket Book')
tree.heading('Budget', text = 'Budget')

tree.column("ID", width = 25, anchor = CENTER)
tree.column("Name", width = 75, anchor = CENTER)
tree.column("Contact", width = 90, anchor = CENTER)
tree.column("Email", width = 300, anchor = CENTER)
tree.column("Address", width = 185, anchor = CENTER)
tree.column("Passengers", width = 94, anchor = CENTER)
tree.column("Rooms", width = 57, anchor = CENTER)
tree.column("Ticket Type", width = 91, anchor = CENTER)
tree.column("Package", width = 75, anchor = CENTER)
tree.column("Tour Type", width = 105, anchor = CENTER)
tree.column("Package Category", width = 150, anchor = CENTER)
tree.column("Tour Date", width = 88, anchor = CENTER)
tree.column("Meal", width = 50, anchor = CENTER)
tree.column("Ticket Book", width = 95, anchor = CENTER)
tree.column("Budget", width = 60, anchor = CENTER)

# Treeview style
style = ttk.Style()
style.configure("Treeview", fieldbackground = "#1AAAE9", background = "#1AAAE9", foreground = "black", rowheight = 25, font = ("Nunito", 12))
style.configure("Treeview.Heading", background = "#1AAAE9", foreground = "black", rowheight = 35, font = ("Nunito", 13))

# Data section query
cursor.execute("select * from clients")

# Data display
for r in cursor:
    ID = r[0]
    N = r[1]
    C = r[2]
    E = r[3]
    A = r[4]
    P = r[5]
    R = r[6]
    TIC_TYPE = r[7]
    PAC = r[8]
    TOUR_TYPE = r[9]
    PAC_CAT = r[10]
    D = r[11]
    M = r[12]
    TICK_BOOK = r[13]
    B = r[14]
    data = (ID, N, C, E, A, P, R, TIC_TYPE, PAC, TOUR_TYPE, PAC_CAT, D, M, TICK_BOOK, B)
    tree.insert(parent = "", index = 0, values = data)

# Treeview geometry
tree.grid(row = 2, column = 0)

# Show enquiry window mainloop termination
show_enquiry_window.mainloop()
from tkinter import *
from tkinter import messagebox
from datetime import *
from mysql.connector import *
from tkinter import ttk

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

# Search client function
def search_client():
    n = search_client_window_client_name_entry.get()
    nt = (n,)
    show_enquiry_window = Toplevel(search_client_window)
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
    cursor.execute("select * from clients where client_name = %s", nt)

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

# Search Client Window
search_client_window = Tk()
search_client_window.geometry("475x220+550+150")
search_client_window.title("Search Client window")
search_client_window.config(background = "#1AAAE9")
icon = PhotoImage(file = "icon.png")
search_client_window.iconphoto(True, icon)

# Search Client Window heading
search_client_window_heading_label = Label(search_client_window, text = "Search Client", bg = "#1AAAE9",  fg = "white", font = ("Nunito 30 bold"))

# Search Client Window label
search_client_window_client_name_label = Label(search_client_window, text = "Client Name:", bg = "#1AAAE9",  fg = "white", font = ("Nunito", 20))

# Search Client Window entry
search_client_window_client_name_entry = Entry(search_client_window, font = ("Nunito", 20))

# Search Client Window button
search_client_window_search_button = Button(search_client_window, text = "Search client", bg = "#25A818", font = ("nunito", 20), command = search_client)
search_client_window_cancel_button = Button(search_client_window, text = "Cancel", bg = "#DA1616", font = ("Nunito", 20), command = search_client_window.quit)

# Search Client Window label geometry
search_client_window_heading_label.place(x = 100, y = 25)
search_client_window_client_name_label.place(x = 0, y = 100)

# Search Client Window entry geometry
search_client_window_client_name_entry.place(x = 160, y = 100)

# Search Client Window button geometry
search_client_window_search_button.place(x = 80, y = 150)
search_client_window_cancel_button.place(x = 300, y = 150)

# Search Client Window mainloop termination
search_client_window.mainloop()
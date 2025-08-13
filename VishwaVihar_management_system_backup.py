from tkinter import * # for tkinter widgets
from tkinter import messagebox # for messageboxes
from datetime import * # for time
from mysql.connector import * # for database connection
from tkinter import ttk # for tree view

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

# Main window
main_window = Tk()
main_window.geometry("1550x800+0+0")
main_window.title("VishwaVihar tour packages")
icon = PhotoImage(file = "icon.png")
main_window.iconphoto(True, icon)
main_window.config(background = "#1AAAE9")

# Checking Log in state
login_flag = 0

# Function for log in Button
def login():
    # Login window
    login_window = Toplevel(main_window)
    login_window.title("Log in window")
    icon = PhotoImage(file = "icon.png")
    login_window.iconphoto(True, icon)
    login_window.geometry("455x180+550+150")
    login_window.config(background = "#1AAAE9")
    
    # Login function
    def login():
        global login_flag
        password_flag = 0
        u = login_window_username_entry.get()
        p = login_window_password_entry.get()
        ut = (u,)
        cursor.execute("select employee_password from registration_user where employee_user_name = %s", ut)
        database_p = cursor.fetchone()
        if(database_p == None):
            password_flag = 1
        if(u == "" or p == ""):
            messagebox.showerror("Error", "Please fill all the details")
            login_flag = 0
        elif(password_flag):
            messagebox.showerror("Error", "User not found")
            login_flag = 0
        elif(database_p[0] == p):
            messagebox.showinfo("Successful", "Log in successful!")
            cursor.execute("insert into log_in_users (employee_user_name, employee_user_password) values (%s, %s)", (u, p))
            connection.commit() 
            login_window_username_entry.delete(0, END)
            login_window_password_entry.delete(0, END)
            login_flag = 1
            login_window.quit()
           
    # Registration function
    def registeration():
        email_id_flag = user_name_flag = 0
        u = login_window_username_entry.get()
        ut = (u,)
        registration_window = Toplevel(login_window)
        registration_window.title("VishwaVihar Tour packages - Registration window")
        registration_window.geometry("490x340+550+150")
        registration_window.config(background = "#1AAAE9")
        def register():
            e_id = registration_window_employee_id_entry.get()
            e_nm = registration_window_employee_name_entry.get()
            e_ue = registration_window_user_email_entry.get()
            e_un = registration_window_username_entry.get()
            e_up = registration_window_userpassword_entry.get()
            e_cp = registration_window_userpassword_confirm_entry.get()
            cursor.execute("select employee_email from registration_user where employee_user_name = %s", ut)
            database_email_id = cursor.fetchone()
            cursor.execute("select employee_user_name from registration_user where employee_user_name = %s", ut)
            database_user_name = cursor.fetchone()
            if(database_email_id != None):
                email_flag = 1
            if(database_user_name != None):
                user_name_flag = 1
            if(e_id != "" and e_nm != "" and e_ue != "" and e_un != "" and e_up != "" and e_cp != "" and e_cp == e_up):
                cursor.execute("insert into registration_user values(%s, %s, %s, %s, %s)", (e_id, e_nm, e_ue, e_un, e_up))
                connection.commit()
                messagebox.showinfo("Successful", "Data inserted successfuly!")
                registration_window_employee_id_entry.delete(0, END)
                registration_window_employee_name_entry.delete(0, END)
                registration_window_user_email_entry.delete(0, END)
                registration_window_username_entry.delete(0, END)
                registration_window_userpassword_entry.delete(0, END)
                registration_window_userpassword_confirm_entry.delete(0, END)
                registration_window.destroy()
            elif(email_flag):
                messagebox.showerror("Error", "This email is already register")
            elif(e_id == "" or e_nm == "" or e_ue == "" or e_un == "" or e_up == ""):
                messagebox.showerror("Error", "Please fill all the details!")
            else:
                messagebox.showerror("Error", "Something went wrong!")
                registration_window.destroy()
        
        # Registration window Heading
        registration_window_heading_label = Label(registration_window, text = "Employee Registration", fg = "white", bg = "#1AAAE9", font = ("Nunito", 30))
        registration_window_employee_id_label = Label(registration_window, text = "Employee ID:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_employee_id_entry = Entry(registration_window, font = ("Nunito", 18))
        registration_window_employee_name_label = Label(registration_window, text = "Employee Name:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_employee_name_entry = Entry(registration_window, font = ("Nunito", 18))
        registration_window_username_label = Label(registration_window, text = "Create username:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_username_entry = Entry(registration_window, font = ("Nunito", 18))
        registration_window_user_email_label = Label(registration_window, text = "Email: ", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_user_email_entry = Entry(registration_window, font = ("Nunito", 18))
        registration_window_userpassword_label = Label(registration_window, text = "Create Password: ", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_userpassword_entry = Entry(registration_window, show = "*", font = ("Nunito", 18))
        registration_window_userpassword_confirm_label = Label(registration_window, text = "Confirm Password: ", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        registration_window_userpassword_confirm_entry = Entry(registration_window, show = "*", font = ("Nunito", 18))
        registration_window_register_button = Button(registration_window, text = "Register", bg = "#25A818", font = ("Nunito", 20), command = register)
        registration_window_cancel_button = Button(registration_window, text = "Cancel", bg = "#DA1616", font = ("Nunito", 20), command = registration_window.quit)

        # Registration window geometry
        registration_window_heading_label.grid(row = 0, column = 0, columnspan = 2)
        registration_window_employee_id_label.grid(row = 1, column = 0, pady = 2)
        registration_window_employee_id_entry.grid(row = 1, column = 1, pady = 2)
        registration_window_employee_name_label.grid(row = 2, column = 0, pady = 2)
        registration_window_employee_name_entry.grid(row = 2, column = 1, pady = 2)
        registration_window_username_label.grid(row = 3, column = 0, pady = 2)
        registration_window_username_entry.grid(row = 3, column = 1, pady = 2)
        registration_window_user_email_label.grid(row = 4, column = 0, pady = 2)
        registration_window_user_email_entry.grid(row = 4, column = 1, pady = 2)
        registration_window_userpassword_label.grid(row = 5, column = 0, pady = 2)
        registration_window_userpassword_entry.grid(row = 5, column = 1, pady = 2)
        registration_window_userpassword_confirm_label.grid(row = 6, column = 0, pady = 2)
        registration_window_userpassword_confirm_entry.grid(row = 6, column = 1, pady = 2)
        registration_window_register_button.grid(row = 7, column = 0, pady = 5)
        registration_window_cancel_button.grid(row = 7, column = 1, pady = 5)

        # Registration mainloop termination
        registration_window.mainloop()
    
    # Login window widget
    login_window_username_label = Label(login_window, text = "Username:", bg = "#1AAAE9", font = ("Nunito", 22))
    login_window_username_entry = Entry(login_window, font = ("Nunito", 20))
    login_window_password_label = Label(login_window, text = "Password:", bg = "#1AAAE9", font = ("Nunito", 22))
    login_window_password_entry = Entry(login_window, show = "*", font = ("Nunito", 20))
    login_window_login_button = Button(login_window, text = "Log In", bg = "#25A818", font = ("Nunito", 20), command = login)
    login_window_registeration_button = Button(login_window, text = "Register", bg = "#1AAAE9", font = ("Nunito", 20), command = registeration)
    login_window_cancel_button = Button(login_window, text = "Cancel", bg = "#DA1616", font = ("Nunito", 20), command = login_window.quit)

    # Login window widget geometry
    login_window_username_label.grid(row = 0, column = 0)
    login_window_username_entry.grid(row = 0, column = 1, columnspan = 2)
    login_window_password_label.grid(row = 1, column = 0)
    login_window_password_entry.grid(row = 1, column = 1, columnspan = 2)
    login_window_login_button.grid(row = 2, column = 0, pady = 5)
    login_window_registeration_button.grid(row = 2, column = 1, pady = 5)
    login_window_cancel_button.grid(row = 2, column = 2, pady = 5)
    
    # Login window mainloop termination
    login_window.mainloop()

# Add client function
def add_client():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:
        cli_name = data_entry_frame_left_frame_client_name_entry.get()
        cli_con_no = data_entry_frame_left_frame_contact_number_entry.get()
        cli_email = data_entry_frame_left_frame_email_entry.get()
        cli_add = data_entry_frame_left_frame_address_entry.get()
        cli_no_passenger = data_entry_frame_left_frame_number_of_passengers_entry.get()
        cli_no_rooms = data_entry_frame_left_frame_number_of_rooms_entry.get()
        cli_ticket_type = data_entry_frame_left_frame_ticket_type_selected_option.get()
        cli_package_sele = data_entry_frame_right_frame_package_entry.get()
        cli_tour_type = data_entry_frame_right_frame_tour_type_selected_option.get()
        cli_pacakge_cate = data_entry_frame_right_frame_package_category_entry.get()
        cli_tour_date = data_entry_frame_right_frame_tour_date_entry.get()
        cli_meal = data_entry_frame_right_frame_meal_pref_selected_option.get()
        cli_ticket_booked = data_entry_frame_right_frame_ticket_booked_by_selected_option.get()
        cli_budget = data_entry_frame_right_frame_budget_entry.get()
    
        if(cli_name == "" or cli_con_no == "" or cli_email == "" or cli_add == "" or cli_no_passenger == "" or cli_no_rooms == "" or cli_ticket_type == "Ticket Type" or cli_package_sele == "" or cli_tour_type == "Tour Type" or cli_pacakge_cate == "" or cli_tour_date == "" or cli_meal == "Meal Preference" or cli_ticket_booked == "Ticket Booked By" or cli_budget == ""):
            messagebox.showerror("Error", "Please fill all the details")
        else:
            cursor.execute("insert into clients (client_name, client_contact_no, client_email, client_address, client_no_passengers, client_no_rooms, client_ticket_type, client_package_selected, client_tour_type, client_package_category, client_tour_date, client_meal_prefer, client_ticket_booked_by, client_budget) values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (cli_name, cli_con_no, cli_email, cli_add, cli_no_passenger, cli_no_rooms, cli_ticket_type, cli_package_sele, cli_tour_type, cli_pacakge_cate, cli_tour_date, cli_meal, cli_ticket_booked, cli_budget))
            connection.commit()
            messagebox.showinfo("Success", "Client inserted successfuly")
            data_entry_frame_left_frame_client_name_entry.delete(0, END)
            data_entry_frame_left_frame_contact_number_entry.delete(0, END)
            data_entry_frame_left_frame_email_entry.delete(0, END)
            data_entry_frame_left_frame_address_entry.delete(0, END)
            data_entry_frame_left_frame_number_of_passengers_entry.delete(0, END)
            data_entry_frame_left_frame_number_of_rooms_entry.delete(0, END)
            data_entry_frame_left_frame_ticket_type_selected_option.set("Ticket Type")
            data_entry_frame_right_frame_package_entry.delete(0, END)
            data_entry_frame_right_frame_tour_type_selected_option.set("Tour Type")
            data_entry_frame_right_frame_package_category_entry.delete(0, END)
            data_entry_frame_right_frame_tour_date_entry.delete(0, END)
            data_entry_frame_right_frame_meal_pref_selected_option.set("Meal Preference")
            data_entry_frame_right_frame_ticket_booked_by_selected_option.set("Ticket Booked By")
            data_entry_frame_right_frame_budget_entry.delete(0, END)

# Search client function
def search_client():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:    
        # Search Client Window
        search_client_window = Toplevel(main_window)
        search_client_window.geometry("475x220+550+150")
        search_client_window.title("Search Client window")
        search_client_window.config(background = "#1AAAE9")
        icon = PhotoImage(file = "icon.png")
        search_client_window.iconphoto(True, icon)
    
        # Search client function
        def search():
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

        # Search Client Window heading
        search_client_window_heading_label = Label(search_client_window, text = "Search Client", bg = "#1AAAE9",  fg = "white", font = ("Nunito 30 bold"))

        # Search Client Window label
        search_client_window_client_name_label = Label(search_client_window, text = "Client Name:", bg = "#1AAAE9",  fg = "white", font = ("Nunito", 20))

        # Search Client Window entry
        search_client_window_client_name_entry = Entry(search_client_window, font = ("Nunito", 20))

        # Search Client Window button
        search_client_window_search_button = Button(search_client_window, text = "Search client", bg = "#25A818", font = ("nunito", 20), command = search)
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

# Show enquiry function
def show_enquiry():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:    
        # Show enquiry window
        show_enquiry_window = Toplevel(main_window)
        show_enquiry_window.title("Show enquiry window")
        show_enquiry_window.geometry("1550x800+0+0")
        icon = PhotoImage(file = "icon.png")
        show_enquiry_window.iconphoto(True, icon)
        show_enquiry_window.config(background = "#1AAAE9")

        # Show enquiry Window heading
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

# Show packages function
def show_packages():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:    
        # Show Packages Window
        show_packages_window = Toplevel(main_window)
        show_packages_window.geometry("1000x360+280+150")
        show_packages_window.title("Show packages window")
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

# Add packages function
def add_packages():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:    
        # Add Packages window
        add_packages_window = Toplevel(main_window)
        add_packages_window.geometry("600x360+550+150")
        add_packages_window.title("Add packages window")
        add_packages_window.config(background = "#1AAAE9")
        icon = PhotoImage(file = "icon.png")
        add_packages_window.iconphoto(True, icon)
    
        # Function definition for add package button
        def add():
            package_name = add_packages_window_package_name_entry.get()
            package_destination_from = add_packages_window_package_destination_from_entry.get()
            package_destination_to = add_packages_window_package_destination_to_entry.get()
            number_of_days = add_packages_window_number_of_days_entry.get()
            if(package_name == "" or package_destination_from == "" or package_destination_to == "" or number_of_days == ""):
                messagebox.showerror("Error!", "Please check the details!")
            else:
                checking_in_packages = 0
                pt = (package_name,)
                cursor.execute("select package_id from packages where package_name = %s", pt)
                checking_in_packages = cursor.fetchone()
                if(checking_in_packages):
                    messagebox.showerror("Error!", "Package already exist")
                else:
                    cursor.execute("insert into packages (package_name, package_destination_from, package_destination_to, no_of_days) values (%s, %s, %s, %s)", (package_name, package_destination_from, package_destination_to, number_of_days))
                    connection.commit()
                    messagebox.showinfo("Success!", "Package added!")
                    add_packages_window_package_name_entry.delete(0, END)
                    add_packages_window_package_destination_from_entry.delete(0, END)
                    add_packages_window_package_destination_to_entry.delete(0, END)
                    add_packages_window_number_of_days_entry.delete(0, END)
                
        # Add Packages window labels
        add_packages_window_heading_label = Label(add_packages_window, text = "Add Packages", fg = "white", bg = "#1AAAE9", font = ("Nunito 30 bold"))
        add_packages_window_package_name_label = Label(add_packages_window, text = "Package Name:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 20))
        add_packages_window_package_name_entry = Entry(add_packages_window, font = ("Nunito", 18))
        add_packages_window_package_destination_from_label = Label(add_packages_window, text = "Package Destination from:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 20))
        add_packages_window_package_destination_from_entry = Entry(add_packages_window, font = ("Nunito", 18))
        add_packages_window_package_destination_to_label = Label(add_packages_window, text = "Package Destination to:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 20))
        add_packages_window_package_destination_to_entry = Entry(add_packages_window, font = ("Nunito", 18))
        add_packages_window_number_of_days_label = Label(add_packages_window, text = "No of days:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 20))
        add_packages_window_number_of_days_entry = Entry(add_packages_window, font = ("Nunito", 18))
        add_packages_window_add_package_button = Button(add_packages_window, text = "Add Package", bg = "#25A818", font = ("Nunito", 20), command = add)
        add_packages_window_cancel_button = Button(add_packages_window, text = "Cancel", bg = "#DA1616", font = ("Nunito", 20), command = add_packages_window.destroy)

        # Add Packages window label geometry
        add_packages_window_heading_label.place(x = 190, y = 25)
        add_packages_window_package_name_label.place(x = 0, y = 100)
        add_packages_window_package_destination_from_label.place(x = 0, y = 150)
        add_packages_window_package_destination_to_label.place(x = 0, y = 200)
        add_packages_window_number_of_days_label.place(x = 0, y = 250)

        # Add Packages window entry geometry
        add_packages_window_package_name_entry.place(x = 200, y = 105)
        add_packages_window_package_destination_from_entry.place(x = 325, y = 155)
        add_packages_window_package_destination_to_entry.place(x = 295, y = 205)
        add_packages_window_number_of_days_entry.place(x = 145, y = 255)

        # Add Packages window button geometry
        add_packages_window_add_package_button.place(x = 30, y = 300)
        add_packages_window_cancel_button.place(x = 300, y = 300)

        # Add Packages window mainloop termination
        add_packages_window.mainloop()

# Remove packages function
def remove_packages():
    if(login_flag == 0):
        messagebox.showerror("Error", "Log in first")
    else:    
        # Remove Package window
        remove_package_window = Toplevel(main_window)
        remove_package_window.title("Remove Package window")
        icon = PhotoImage(file = "icon.png")
        remove_package_window.iconphoto(True, icon)
        remove_package_window.geometry("455x200+550+150")
        remove_package_window.config(background = "#1AAAE9")
    
        # Remove button function
        def remove_package():
            checking_package =  0
            package_name = remove_package_window_package_name_entry.get()
            pt = (package_name,)
            cursor.execute("select package_id from packages where package_name = %s", pt)
            checking_package = cursor.fetchone()
            if(checking_package == 0):
                messagebox.showerror("Error", "Package does not exist")
            else:
                if(package_name == ""):
                    messagebox.showerror("Error", "Please fiil the details")
                else:
                    cursor.execute("delete from packages where package_name = %s", pt)
                    connection.commit()
                    messagebox.showinfo("Success", "Package deleted")
                    remove_package_window.destroy()
    
        # Remove package window labels
        remove_package_window_heading_label = Label(remove_package_window, text = "Remove Package", fg = "white", bg = "#1AAAE9", font = ("Nunito 30 bold"))
        remove_package_window_package_name_label = Label(remove_package_window, text = "Package Name:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
        remove_package_window_package_name_entry = Entry(remove_package_window, font = ("Nunito", 18))
        remove_package_window_remove_button = Button(remove_package_window, text = "Remove", fg = "black", bg = "#DA1616", font = ("Nunito", 18), command = remove_package)
        remove_package_window_cancel_button = Button(remove_package_window, text = "Cancel", fg = "white", bg = "black", font = ("Nunito", 18), command = remove_package_window.destroy)

        # Remove package window label geometry
        remove_package_window_heading_label.place(x = 65, y = 25)
        remove_package_window_package_name_label.place(x = 0, y = 100)

        # Remove package window entry geometry
        remove_package_window_package_name_entry.place(x = 180, y = 100)

        # Remove package window button geometry
        remove_package_window_remove_button.place(x = 130, y = 150)
        remove_package_window_cancel_button.place(x = 250, y = 150)

        # Remove Package window mainloop termination
        remove_package_window.mainloop()

# Heading Frame widget
heading_frame = Frame(main_window, bd = 10, relief = RIDGE).place(relx = 0, rely = 0, relheight = 0.26, relwidth = 1.0)
img = PhotoImage(file = "resized.png")
heading_frame_logo_image_frame = Frame(heading_frame).place(relx = 0.01, rely = 0.02, relheight = 0.2, relwidth = 0.3)
heading_frame_logo_image_label = Label(heading_frame_logo_image_frame, image = img).grid(row = 0, column = 0, padx = 35, pady = 30)
heading_frame_title_frame = Frame(heading_frame).place(relx = 0.4, rely = 0.02, relheight = 0.2, relwidth = 0.59)
heading_frame_title_label = Label(heading_frame_title_frame, text = "Client Management System", fg = "#1AAAE9", font = ("Raleway", 40)).place(x = 800, y = 50)
heading_frame_login_button = Button(heading_frame_title_frame, bg = "#1AAAE9", text = "Login", font = ("Nunito", 20), command = login)
heading_frame_login_button.place(x = 800, y = 140)

# Data Entry Frame Widget
data_entry_frame = Frame(main_window, bd = 10, relief = RIDGE).place(relx = 0, rely = 0.27, relheight = 0.53, relwidth = 0.7)

# Data Entry Inner Frame Widgets
data_entry_frame_left_frame = Frame(data_entry_frame).place(relx = 0.01, rely = 0.3, relheight = 0.46, relwidth = 0.34)
data_entry_frame_right_frame = Frame(data_entry_frame).place(relx = 0.35, rely = 0.3, relheight = 0.46, relwidth = 0.34)

# Data Entry Left Frame Labels
data_entry_frame_left_frame_client_name_label = Label(data_entry_frame_left_frame, text = "Client name:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.31, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_contact_number_label = Label(data_entry_frame_left_frame, text = "Contact Number:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.37, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_email_label = Label(data_entry_frame_left_frame, text = "Email ID:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.43, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_address_label = Label(data_entry_frame_left_frame, text = "Residencial address:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.49, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_number_of_passengers_label = Label(data_entry_frame_left_frame, text = "Number of passengers:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.55, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_number_of_rooms_label = Label(data_entry_frame_left_frame, text = "Number of rooms:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.61, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_ticket_type_label = Label(data_entry_frame_left_frame, text = "Ticket type:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.67, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_add_button = Button(data_entry_frame_left_frame, text = "Add Client", bg = "#1AAAE9", font = ("Raleway", 18), command = add_client).place(relx = 0.01, rely = 0.73, relheight = 0.05, relwidth = 0.17)

# Data Entry Right Frame Labels
data_entry_frame_right_frame_package_label = Label(data_entry_frame_right_frame, text = "Package selected:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.31, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_tour_type_label = Label(data_entry_frame_right_frame, text = "Tour type:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.37, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_package_category_label = Label(data_entry_frame_right_frame, text = "Package Category:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.43, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_tour_date_label = Label(data_entry_frame_right_frame, text = "Tour dates:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.49, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_meal_pref_label = Label(data_entry_frame_right_frame, text = "Meal perfer:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.55, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_ticket_booked_by_label = Label(data_entry_frame_right_frame, text = "Ticket booked by:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.61, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_budget_label = Label(data_entry_frame_right_frame, text = "Budget:", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.67, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_cancel_button = Button(data_entry_frame_right_frame, text = "Cancel", bg = "#1AAAE9", font = ("Raleway", 18)).place(relx = 0.35, rely = 0.73, relheight = 0.05, relwidth = 0.17)

# Data Entry Left Frame Entry
data_entry_frame_left_frame_client_name_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_contact_number_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_email_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_address_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_number_of_passengers_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_number_of_rooms_entry = Entry(data_entry_frame_left_frame, font = ("Raleway", 18))
data_entry_frame_left_frame_ticket_type_selected_option = StringVar()
data_entry_frame_left_frame_ticket_type_selected_option.set("Ticket Type")
data_entry_frame_left_frame_ticket_type_option_list = ["Bus Ticket", "Train Ticket", "Air Ticket"]
data_entry_frame_left_frame_ticket_type_option_menu = OptionMenu(main_window, data_entry_frame_left_frame_ticket_type_selected_option, *data_entry_frame_left_frame_ticket_type_option_list)
data_entry_frame_left_frame_ticket_type_option_menu.config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_left_frame_ticket_type_option_menu['menu'].config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")

data_entry_frame_left_frame_client_name_entry.place(relx = 0.18, rely = 0.31, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_contact_number_entry.place(relx = 0.18, rely = 0.37, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_email_entry.place(relx = 0.18, rely = 0.43, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_address_entry.place(relx = 0.18, rely = 0.49, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_number_of_passengers_entry.place(relx = 0.18, rely = 0.55, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_number_of_rooms_entry.place(relx = 0.18, rely = 0.61, relheight = 0.05, relwidth = 0.17)
data_entry_frame_left_frame_ticket_type_option_menu.place(relx=0.18, rely=0.67, relheight=0.05, relwidth=0.17)

# Data Entry Right Frame Entry
data_entry_frame_right_frame_package_entry = Entry(data_entry_frame_right_frame, font = ("Raleway", 18))
data_entry_frame_right_frame_tour_type_selected_option = StringVar()
data_entry_frame_right_frame_tour_type_selected_option.set("Tour Type")
data_entry_frame_right_frame_tour_type_option_list = ["Group Trip", "Family Trip", "Indivisual Trip"]
data_entry_frame_right_frame_tour_type_option_menu = OptionMenu(main_window, data_entry_frame_right_frame_tour_type_selected_option, *data_entry_frame_right_frame_tour_type_option_list)
data_entry_frame_right_frame_tour_type_option_menu.config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_tour_type_option_menu['menu'].config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_package_category_entry = Entry(data_entry_frame_right_frame, font = ("Raleway", 18))
data_entry_frame_right_frame_tour_date_entry = Entry(data_entry_frame_right_frame, font = ("Raleway", 18))
data_entry_frame_right_frame_meal_pref_selected_option = StringVar()
data_entry_frame_right_frame_meal_pref_selected_option.set("Meal Preference")
data_entry_frame_right_frame_meal_pref_option_list = ["Veg", "Non-Veg"]
data_entry_frame_right_frame_meal_pref_option_menu = OptionMenu(main_window, data_entry_frame_right_frame_meal_pref_selected_option, *data_entry_frame_right_frame_meal_pref_option_list)
data_entry_frame_right_frame_meal_pref_option_menu['menu'].config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_meal_pref_option_menu.place(relx = 0.52, rely = 0.55, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_ticket_booked_by_selected_option = StringVar()
data_entry_frame_right_frame_ticket_booked_by_selected_option.set("Ticket Booked By")
data_entry_frame_right_frame_ticket_booked_by_option_list = ["Own", "Vishwavihar Holidays"]
data_entry_frame_right_frame_ticket_booked_by_option_menu = OptionMenu(main_window, data_entry_frame_right_frame_ticket_booked_by_selected_option, *data_entry_frame_right_frame_ticket_booked_by_option_list)
data_entry_frame_right_frame_ticket_booked_by_option_menu['menu'].config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_ticket_booked_by_option_menu.config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_budget_entry = Entry(data_entry_frame_right_frame, font = ("Raleway", 18))

data_entry_frame_right_frame_package_entry.place(relx = 0.52, rely = 0.31, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_tour_type_option_menu.place(relx = 0.52, rely = 0.37, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_package_category_entry.place(relx = 0.52, rely = 0.43, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_tour_date_entry.place(relx = 0.52, rely = 0.49, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_meal_pref_option_menu.config(font=("Raleway", 18), bg = "#1AAAE9", fg = "white")
data_entry_frame_right_frame_ticket_booked_by_option_menu.place(relx = 0.52, rely = 0.61, relheight = 0.05, relwidth = 0.17)
data_entry_frame_right_frame_budget_entry.place(relx = 0.52, rely = 0.67, relheight = 0.05, relwidth = 0.17)

# Option Frame Widget
option_frame = Frame(main_window, bd = 10, relief = RIDGE).place(relx = 0.71, rely = 0.27, relheight = 0.53, relwidth = 0.29)
option_frame_heading_frame = Frame(option_frame, bd = 10, relief = RIDGE, bg = "#1AAAE9").place(relx = 0.72, rely = 0.3, relheight = 0.1, relwidth = 0.27)
option_frame_heading_frame_heading_label = Label(option_frame_heading_frame, text = "Options", bg = "#1AAAE9", fg = 'white', font = ("Raleway", 30)).place(relx = 0.73, rely = 0.32, relheight = 0.06, relwidth = 0.25)
option_frame_options_frame = Frame(option_frame).place(relx = 0.72, rely = 0.43, relheight = 0.35, relwidth = 0.27)
option_frame_options_frame_search_client_button = Button(option_frame_options_frame, text = "Search client", font = ("Raleway", 18), command = search_client).place(relx = 0.72, rely = 0.43, relheight = 0.06, relwidth = 0.27) 
option_frame_options_frame_show_enquery_button = Button(option_frame_options_frame, text = "Show enquiry History", font = ("Raleway", 18), command = show_enquiry).place(relx = 0.72, rely = 0.5, relheight = 0.06, relwidth = 0.27)
option_frame_options_frame_show_packages_button = Button(option_frame_options_frame, text = "Show packages", font = ("Raleway", 18), command = show_packages).place(relx = 0.72, rely = 0.57, relheight = 0.06, relwidth = 0.27)
option_frame_options_frame_add_package_button = Button(option_frame_options_frame, text = "Add package", font = ("Raleway", 18), command = add_packages).place(relx = 0.72, rely = 0.64, relheight = 0.06, relwidth = 0.27)
option_frame_options_frame_remove_package_button = Button(option_frame_options_frame, text = "Remove package", font = ("Raleway", 18), command = remove_packages).place(relx = 0.72, rely = 0.71, relheight = 0.06, relwidth = 0.27)

# Contact Frame widget
contact_frame = Frame(main_window, bd = 10, relief = RIDGE).place(relx = 0, rely = 0.81, relheight = 0.19, relwidth = 1.0)
contact_frame_email_label = Label(contact_frame, text = "Email:", font = ("Raleway", 18)).place(relx = 0.01, rely = 0.83, relheight = 0.05, relwidth = 0.05)
contact_frame_email_entry = Label(contact_frame, text = "smile@vishwaviharholidays.com", font = ("Raleway", 15)).place(relx = 0.01, rely = 0.87, relheight = 0.05, relwidth = 0.19)
contact_frame_contact_label = Label(contact_frame, text = "Contact:", font = ("Raleway", 18)).place(relx = 0.5, rely = 0.83, relheight = 0.05, relwidth = 0.06)
contact_frame_contact_entry = Label(contact_frame, text = "+91 7506900549 | 9920120183", font = ("Raleway", 15)).place(relx = 0.45, rely = 0.87, relheight = 0.05, relwidth = 0.19)
contact_frame_address_label = Label(contact_frame, text = "Address:", font = ("Raleway", 18)).place(relx = 0.7, rely = 0.83, relheight = 0.05, relwidth = 0.07)
contact_frame_address_entry1 = Label(contact_frame, text = "Madhukar CHS(Shree Apartment), First Floor,", font = ("Raleway", 15)).place(relx = 0.7, rely = 0.87, relheight = 0.03, relwidth = 0.261)
contact_frame_address_entry2 = Label(contact_frame, text = "Room No. 101, Devi Ahilya Bai Chowk,", font = ("Raleway", 15)).place(relx = 0.7, rely = 0.9, relheight = 0.03, relwidth = 0.22)
contact_frame_address_entry3 = Label(contact_frame, text = "Near Khidki Vada, Kalyan West, Dist - Thane,", font = ("Raleway", 15)).place(relx = 0.7, rely = 0.93, relheight = 0.03, relwidth = 0.26)
contact_frame_address_entry4 = Label(contact_frame, text = "421 301 , Maharashtra, India.", font = ("Raleway", 15)).place(relx = 0.7, rely = 0.96, relheight = 0.03, relwidth = 0.17)

# Mainloop termination
main_window.mainloop()
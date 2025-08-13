from tkinter import *
from tkinter import messagebox
from mysql.connector import *

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

# Login window
login_window = Tk()
login_window.title("Log in window")
icon = PhotoImage(file = "icon.png")
login_window.iconphoto(True, icon)
login_window.geometry("455x180+550+150")
login_window.config(background = "#1AAAE9")

# Login function
def login():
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
    elif(password_flag):
        messagebox.showerror("Error", "User not found")
    elif(database_p[0] == p):
        messagebox.showinfo("Successful", "Log in successful!")
        login_window_username_entry.delete(0, END)
        login_window_password_entry.delete(0, END)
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
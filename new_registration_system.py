from tkinter import *
from tkinter import messagebox
from datetime import *
from mysql.connector import *

# MySQL connection
database_connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = database_connection.cursor()
    
# Registration window
registration_window = Tk()
registration_window.title("VishwaVihar Tour packages - Registration window")
registration_window.geometry("490x340+550+150")
registration_window.config(background = "#1AAAE9")
icon = PhotoImage(file = "icon.png")
registration_window.iconphoto(True, icon)

# Register functions
def register():
    e_id = registration_window_employee_id_entry.get()
    e_nm = registration_window_employee_name_entry.get()
    e_ue = registration_window_user_email_entry.get()
    e_un = registration_window_username_entry.get()
    e_up = registration_window_userpassword_entry.get()
    e_cp = registration_window_userpassword_confirm_entry.get()
    if(e_id != "" and e_nm != "" and e_ue != "" and e_un != "" and e_up != "" and e_cp != "" and e_cp == e_up):
        cursor.execute("insert into registration_user values(%s, %s, %s, %s, %s)", (e_id, e_nm, e_ue, e_un, e_up))
        database_connection.commit()
        messagebox.showinfo("Successful", "Data inserted successfuly!")
        registration_window_employee_id_entry.delete(0, END)
        registration_window_employee_name_entry.delete(0, END)
        registration_window_user_email_entry.delete(0, END)
        registration_window_username_entry.delete(0, END)
        registration_window_userpassword_entry.delete(0, END)
        registration_window_userpassword_confirm_entry.delete(0, END)
        registration_window.quit()
    elif(e_id == "" or e_nm == "" or e_ue == "" or e_un == "" or e_up == ""):
        messagebox.showerror("Error", "Please fill all the details!")
    else:
        messagebox.showerror("Error", "Something went wrong!")
        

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
from tkinter import *
from tkinter import messagebox
from mysql.connector import *

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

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

# Add Packages window
add_packages_window = Tk()
add_packages_window.geometry("600x360+550+150")
add_packages_window.title("Add packages window")
add_packages_window.config(background = "#1AAAE9")
icon = PhotoImage(file = "icon.png")
add_packages_window.iconphoto(True, icon)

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
add_packages_window_cancel_button = Button(add_packages_window, text = "Cancel", bg = "#DA1616", font = ("Nunito", 20), command = add_packages_window.quit)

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
from tkinter import *
from tkinter import messagebox
from mysql.connector import *

# Database connection
connection = connect(host = "localhost", user = "root", password = "kaushik", database = "vishwavihar_record")
cursor = connection.cursor()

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
            remove_package_window.quit()

# Remove Package window
remove_package_window = Tk()
remove_package_window.title("Remove Package window")
icon = PhotoImage(file = "icon.png")
remove_package_window.iconphoto(True, icon)
remove_package_window.geometry("455x200+550+150")
remove_package_window.config(background = "#1AAAE9")

# Remove package window labels
remove_package_window_heading_label = Label(remove_package_window, text = "Remove Package", fg = "white", bg = "#1AAAE9", font = ("Nunito 30 bold"))
remove_package_window_package_name_label = Label(remove_package_window, text = "Package Name:", fg = "white", bg = "#1AAAE9", font = ("Nunito", 18))
remove_package_window_package_name_entry = Entry(remove_package_window, font = ("Nunito", 18))
remove_package_window_remove_button = Button(remove_package_window, text = "Remove", fg = "black", bg = "#DA1616", font = ("Nunito", 18), command = remove_package)
remove_package_window_cancel_button = Button(remove_package_window, text = "Cancel", fg = "white", bg = "black", font = ("Nunito", 18), command = remove_package_window.quit)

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
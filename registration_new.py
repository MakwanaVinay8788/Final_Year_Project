# %%
import tkinter as tk

from tkinter import messagebox as ms
import sqlite3
import re
from PIL import Image, ImageTk
from subprocess import call

# Create main window
window = tk.Tk()
window.geometry("700x700")
window.title("REGISTRATION FORM")
window.configure(background="grey")

image2 = Image.open('plane.jpg')
image2 = image2.resize((700, 700))
background_image = ImageTk.PhotoImage(image2)
background_label = tk.Label(window, image=background_image)
background_label.image = background_image
background_label.place(x=0, y=0)

l1 = tk.Label(window, text="Registration Form", font=("Times new roman", 30, "bold"), bg="#192841", fg="white")
l1.place(x=190, y=50)

# Variables
Name = tk.StringVar()
LastName = tk.StringVar()
address = tk.StringVar()
username = tk.StringVar()
Email = tk.StringVar()
Phoneno = tk.StringVar()
var = tk.IntVar()
age = tk.IntVar()
password = tk.StringVar()
password1 = tk.StringVar()

# Database connection
with sqlite3.connect('evaluation.db') as db:
    cursor = db.cursor()

    # Drop table if exists (WARNING: This will remove existing data)
    cursor.execute("DROP TABLE IF EXISTS admin_registration")

    # Create table with correct column names
    cursor.execute("""
        CREATE TABLE admin_registration (
            Fullname TEXT, 
            Lastname TEXT,
            address TEXT, 
            username TEXT, 
            Email TEXT, 
            Phoneno TEXT, 
            Gender TEXT, 
            age TEXT, 
            password TEXT
        )
    """)
    db.commit()

# Validation Functions
def validate_Name():
    name = Name.get().strip()
    if not name:
        ms.showerror("Error", "First Name cannot be empty!")
        return False
    elif len(name) < 3:
        ms.showerror("Error", "First Name must be at least 3 characters long!")
        return False
    elif not re.match(r"^[A-Za-z]+(?: [A-Za-z]+)*$", name):
        ms.showerror("Error", "First Name must contain only alphabets and single spaces!")
        return False
    return True

def validate_last_name():
    last_name = LastName.get().strip()  # Use the correct variable LastName
    
    if not last_name:
        ms.showerror("Error", "Last Name cannot be empty!")
        return False
    elif len(last_name) < 2:
        ms.showerror("Error", "Last Name must be at least 2 characters long!")
        return False
    elif not re.match(r"^[A-Za-z]+(?:-[A-Za-z]+)?$", last_name):  # Allows hyphenated last names
        ms.showerror("Error", "Last Name must contain only alphabets and may include a single hyphen!")
        return False
    return True

def validate_email():
    email = Email.get().strip()
    
    # Strong email validation regex
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
    
    if not email:
        ms.showerror("Error", "E-mail field cannot be empty!")
        return False
    elif not re.match(pattern, email):
        ms.showerror("Error", "Invalid E-mail format!\n\n✔ Example: user@example.com")
        return False
    return True

def validate_phone():
    phone = Phoneno.get().strip()
    if not re.match(r"^\d{10}$", phone):
        ms.showerror("Error", "Phone number must be exactly 10 digits!")
        return False
    return True

def validate_age():
    age_val = age.get()
    if age_val <= 0 or age_val > 120:
        ms.showerror("Error", "Age must be a valid number between 1 and 120!")
        return False
    return True

def validate_password():
    passwd = password.get()
    special_sym = ['$', '@', '#', '%']
    if len(passwd) < 6:
        ms.showerror("Error", "Password should be at least 6 characters long!")
        return False
    if len(passwd) > 20:
        ms.showerror("Error", "Password should not be longer than 20 characters!")
        return False
    if not any(char.isdigit() for char in passwd):
        ms.showerror("Error", "Password should have at least one numeral!")
        return False
    if not any(char.isupper() for char in passwd):
        ms.showerror("Error", "Password should have at least one uppercase letter!")
        return False
    if not any(char.islower() for char in passwd):
        ms.showerror("Error", "Password should have at least one lowercase letter!")
        return False
    if not any(char in special_sym for char in passwd):
        ms.showerror("Error", "Password should have at least one special character ($@#%)!")
        return False
    if password.get() != password1.get():
        ms.showerror("Error", "Passwords do not match!")
        return False
    return True

def register():
    if not (validate_Name() and validate_last_name() and validate_email() and validate_phone() and validate_age() and validate_password()):
        return  # Stop registration if validation fails

    cursor.execute("INSERT INTO admin_registration (Fullname, Lastname, address, username, Email, Phoneno, Gender, age, password) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                   (Name.get(), LastName.get(), address.get(), username.get(), Email.get(), Phoneno.get(), var.get(), age.get(), password.get()))
    db.commit()
    ms.showinfo("Success", "Registration Successful!")

def toggle_password(entry):
    if entry.cget("show") == "*":
        entry.config(show="")  # Show password
    else:
        entry.config(show="*")  # Hide password
        

# UI Elements
tl = ["First Name", "Last Name", "Address", "E-mail", "Phone Number", "Gender", "Age", "User Name", "Password", "Confirm Password"]
tp = [Name, LastName, address, Email, Phoneno, None, age, username, password, password1]
y_positions = [100, 150, 200, 250, 300, 350, 400, 450, 500, 550]
for i, text in enumerate(tl):
    tk.Label(window, text=f"{text}:", font=("Times new roman", 15, "bold"), bg="snow").place(x=130, y=y_positions[i])
    if tp[i]:
        tk.Entry(window, textvar=tp[i], font=('', 15)).place(x=330, y=y_positions[i])

tk.Radiobutton(window, text="Male", bg="snow", font=("bold", 15), variable=var, value=1).place(x=330, y=350)
tk.Radiobutton(window, text="Female", bg="snow", font=("bold", 15), variable=var, value=2).place(x=440, y=350)

# Password fields with toggle visibility buttons
password_frame = tk.Frame(window)
password_frame.place(x=330, y=500, width=250, height=30)  # Adjust width as needed

t9 = tk.Entry(password_frame, textvariable=password, font=('', 15), show="*", width=20)
t9.pack(side="left", fill="both", expand=True)

toggle_btn1 = tk.Button(password_frame, text="👁", command=lambda: toggle_password(t9), font=("Times new roman", 10), borderwidth=0)
toggle_btn1.pack(side="right")

# Create frame for the confirm password field
confirm_password_frame = tk.Frame(window)
confirm_password_frame.place(x=330, y=550, width=250, height=30)  # Adjust width as needed

t10 = tk.Entry(confirm_password_frame, textvariable=password1, font=('', 15), show="*", width=20)
t10.pack(side="left", fill="both", expand=True)

toggle_btn2 = tk.Button(confirm_password_frame, text="👁", command=lambda: toggle_password(t10), font=("Times new roman", 10), borderwidth=0)
toggle_btn2.pack(side="right")

btn = tk.Button(window, text="Register", bg="#192841", font=("", 20), fg="white", width=9, command=register)
btn.place(x=290, y=600)

window.mainloop()
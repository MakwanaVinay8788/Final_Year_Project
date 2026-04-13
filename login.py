import tkinter as tk
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk
from subprocess import call


# Create main window
root = tk.Tk()
root.configure(bg="black")
root.geometry("1600x900")  # Adjusted window size
root.title("Futuristic Login Form")

# Variables
username = tk.StringVar()
password = tk.StringVar()

# Load Background Image
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
background_image = Image.open("D:\Computer\Desktop\BE Project\Login_plane.jpg")  # Replace with the futuristic image
background_image = background_image.resize((w, h))
background_photo = ImageTk.PhotoImage(background_image)

background_label = tk.Label(root, image=background_photo)
background_label.place(x=0, y=0)

# Function to open registration window
def registration():
    ms.showinfo("Message", "Registration not implemented yet.")

# Function to validate login
def login():
    with sqlite3.connect('evaluation.db') as db:
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS admin_registration (
                Fullname TEXT, 
                address TEXT, 
                username TEXT, 
                Email TEXT, 
                Phoneno TEXT, 
                Gender TEXT, 
                age TEXT, 
                password TEXT
            )""")
        db.commit()

        # Check user credentials
        cursor.execute("SELECT * FROM admin_registration WHERE username = ? AND password = ?", 
                       (username.get(), password.get()))
        result = cursor.fetchall()

        if result:
            ms.showinfo("Message", "Login Successful")
            call(["python", "Main.py"])
        else:
            ms.showerror('Error', 'Invalid Username or Password!')

# Toggle Password Visibility
def toggle_password():
    if txtpass.cget('show') == '*':
        txtpass.config(show='')
        show_hide_btn.config(text="👁")
    else:
        txtpass.config(show='*')
        show_hide_btn.config(text="👁‍")
        
# Function to go back to the previous page
def go_back():
    call(["python", "GUI_main.py"])

# Title Label
title = tk.Label(root, text="Login Portal", font=("Orbitron", 50, "bold"), 
                 fg="#00FFFF", bg="black")
title.place(x=550, y=20)

# Login Frame
frame = tk.Frame(root, width=600, height=450, bg="#0A0A2A", bd=10, relief="ridge")
frame.place(x=500, y=200)

# Username Label & Entry
lbluser = tk.Label(frame, text="Username:", font=("Orbitron", 16, "bold"), fg="#00FFFF", bg="#0A0A2A")
lbluser.grid(row=0, column=0, padx=20, pady=20, sticky="w")

username_entry = tk.Entry(frame, textvariable=username, font=("Consolas", 14), bg="#101032", fg="#00FFFF",
                          insertbackground="#00FFFF", width=30, bd=2, relief="solid")
username_entry.grid(row=0, column=1, padx=20, pady=20, sticky="w")

# Password Label & Entry
lblpass = tk.Label(frame, text="Password:", font=("Orbitron", 16, "bold"), fg="#00FFFF", bg="#0A0A2A")
lblpass.grid(row=1, column=0, padx=20, pady=20, sticky="w")

password_frame = tk.Frame(frame, bg="#101032", bd=2, relief="solid")
password_frame.grid(row=1, column=1, padx=20, pady=20, sticky="w")

txtpass = tk.Entry(password_frame, textvariable=password, font=("Consolas", 14), bg="#101032", fg="#00FFFF",
                   insertbackground="#00FFFF", width=25, bd=0, show="*")
txtpass.pack(side="left", fill="both", expand=True)

show_hide_btn = tk.Button(password_frame, text="👁‍👁", command=toggle_password, 
                          font=("Arial", 12), bg="#0A0A2A", fg="#00FFFF", bd=0)
show_hide_btn.pack(side="right", padx=(5, 5))

# Login Button
btn_log = tk.Button(frame, text="Login", command=login, font=("Orbitron", 14, "bold"), 
                    bg="#00FFFF", fg="black", activebackground="#101032", activeforeground="#00FFFF",
                    width=20, bd=5, relief="ridge")
btn_log.grid(row=2, column=0, columnspan=3, pady=15)

# Create Account Button
btn_reg = tk.Button(frame, text="Create Account", command=registration, font=("Orbitron", 14, "bold"), 
                    bg="#00FFAA", fg="black", activebackground="#101032", activeforeground="#00FFFF",
                    width=20, bd=5, relief="ridge")
btn_reg.grid(row=3, column=0, columnspan=3, pady=10)

# Back Button
btn_back = tk.Button(frame, text="Back", command=go_back, font=("Orbitron", 14, "bold"), 
                     bg="#0AFFD1", fg="black", activebackground="#101032", activeforeground="#00FFFF",
                     width=20, bd=5, relief="ridge")
btn_back.grid(row=4, column=0, columnspan=3, pady=10)

# Run Tkinter Window
root.mainloop()

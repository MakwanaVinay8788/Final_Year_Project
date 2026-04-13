import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox as ms
from subprocess import call

root = tk.Tk()
root.configure(background="black")

# Set window size to full screen
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Fake Instagram Profile Prediction Using Machine Learning")

# === Background Image ===
image2 = Image.open("D:/Computer/Desktop/BE Project/Login_back.jpg")
image2 = image2.resize((w, h))  # Resize the background image to fit the screen
background_image = ImageTk.PhotoImage(image2)

background_label = tk.Label(root, image=background_image)
background_label.image = background_image  # Keep a reference to the image
background_label.place(x=0, y=0)

# === Title Label ===
label_l1 = tk.Label(root, text="Fake Instagram Profile Prediction Using Machine Learning",
                    font=("Verdana", 30, 'bold'), background="black", fg="#00FFFF")  # Cyan to match glowing theme
label_l1.place(relx=0.5, rely=0.1, anchor="center")  # Center title at the top

# === Frame for buttons (Aligned to the dotted portion) ===
frame_alpr = tk.LabelFrame(root, width=500, height=400, bd=5, bg="black", fg="#00FFFF", 
                           font=('Verdana', 14, 'bold'), relief=tk.GROOVE)
frame_alpr.place(relx=0.8, rely=0.5, anchor="center")  # Adjusted relx to place the frame in the dotted portion

# === Button Style ===
button_style = {
    'font': ('Verdana', 14, 'bold'),
    'width': 20,
    'height': 2,
    'bg': "#152238",  # Dark theme color
    'fg': "#FFFFFF",  # White text
    'relief': tk.RAISED,
    'bd': 5
}

# === Button Functions ===
def reg():
    call(["python", "registration_new.py"])

def log():
    call(["python", "login.py"])

def window():
    root.destroy()

# === Buttons ===
button1 = tk.Button(frame_alpr, text="Login", command=log, **button_style)
button1.grid(row=0, column=0, pady=20)

button2 = tk.Button(frame_alpr, text="Register", command=reg, **button_style)
button2.grid(row=1, column=0, pady=20)

button3 = tk.Button(frame_alpr, text="Exit", command=window, font=('Verdana', 14, 'bold'),
                    width=20, height=2, bg="brown", fg="white", relief=tk.RAISED, bd=5)
button3.grid(row=2, column=0, pady=20)

# === Hover Effects for Buttons ===
def on_enter(button, color):
    button.config(bg=color)

def on_leave(button, color):
    button.config(bg=color)

hover_color = "#1E90FF"  # Light blue hover color
for button in [button1, button2, button3]:
    button.bind("<Enter>", lambda event, b=button: on_enter(b, hover_color))
    button.bind("<Leave>", lambda event, b=button: on_leave(b, button_style['bg']))

root.mainloop()

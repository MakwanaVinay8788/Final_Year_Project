import tkinter as tk
from PIL import Image, ImageTk
from subprocess import call
import os
import sys

# === Ensure required images are present ===
bg_path = "D:/Computer/Desktop/BE Project/BG.png"
logo_path = "D:/Computer/Desktop/BE Project/logo1.jpg"

if not os.path.exists(bg_path):
    raise FileNotFoundError(f"Background image '{bg_path}' is missing!")
if not os.path.exists(logo_path):
    raise FileNotFoundError(f"Logo image '{logo_path}' is missing!")

# === Window setup ===
root = tk.Tk()
root.title("MAIN PAGE")
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{w}x{h}+0+0")
root.configure(background="black")

# === Canvas with background ===
canvas = tk.Canvas(root, width=w, height=h, highlightthickness=0)
canvas.pack(fill="both", expand=True)

bg_img = Image.open(bg_path).resize((w, h))
bg_photo = ImageTk.PhotoImage(bg_img)
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# === Logo at the top center ===
logo_img = Image.open(logo_path).resize((130, 130))
logo_photo = ImageTk.PhotoImage(logo_img)
canvas.create_image(w//2, 65, image=logo_photo)  # Updated vertical position

# === Description ===
desc = tk.Label(root, text="...To develop a system that is capable\nTo Predict Instagram Fake Profile...",
                font=('Georgia', 18, 'italic'), bg="#cce6ff", fg="black",
                justify="center", bd=4, relief="groove", padx=20, pady=10)
canvas.create_window(w//2, 560, window=desc)

# === START Button ===
def login():
    script_path = "D:/Computer/Desktop/BE Project/GUI_main.py"
    if not os.path.exists(script_path):
        raise FileNotFoundError(f"The file '{script_path}' does not exist.")
    try:
        call([sys.executable, script_path])
    except Exception as e:
        print(f"Error occurred: {e}")

start_btn = tk.Button(root, text=" START ", command=login, width=18, height=2,
                      font=('Helvetica', 16, 'bold'), bg="#00BFFF", fg="white", activebackground="#1E90FF")
canvas.create_window(w//2, 448, window=start_btn)  # Updated vertical position
root.mainloop()

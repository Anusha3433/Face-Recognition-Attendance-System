import tkinter as tk
import tkinter as tk
from tkinter import messagebox
import os

def register_face():
    os.system("python register.py")

def train_model():
    os.system("python train.py")
    messagebox.showinfo("Success", "Training Completed Successfully")

def detect_attendance():
    os.system("python detect.py")

root = tk.Tk()

root.title("Face Attendance System")
root.geometry("400x350")
root.configure(bg="lightblue")

title = tk.Label(
    root,
    text="Face Attendance System",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)

title.pack(pady=20)

btn1 = tk.Button(
    root,
    text="Register Face",
    command=register_face,
    width=20,
    height=2,
    bg="green",
    fg="white"
)

btn1.pack(pady=10)

btn2 = tk.Button(
    root,
    text="Train Model",
    command=train_model,
    width=20,
    height=2,
    bg="orange",
    fg="white"
)

btn2.pack(pady=10)

btn3 = tk.Button(
    root,
    text="Detect Attendance",
    command=detect_attendance,
    width=20,
    height=2,
    bg="blue",
    fg="white"
)

btn3.pack(pady=10)

btn4 = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    width=20,
    height=2,
    bg="red",
    fg="white"
)

btn4.pack(pady=10)

root.mainloop()
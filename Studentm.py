import tkinter as tk
from tkinter import messagebox
import json

# Load old data
try:
    with open("students.json", "r") as file:
        student = json.load(file)
except:
    student = {}

# Functions
def save_data():
    with open("students.json", "w") as file:
        json.dump(student, file)

def add_student():
    name = name_entry.get()
    marks = marks_entry.get()

    if name and marks:
        student[name] = int(marks)
        save_data()
        messagebox.showinfo("Success", "Student Added Successfully!")

        name_entry.delete(0, tk.END)
        marks_entry.delete(0, tk.END)

    else:
        messagebox.showerror("Error", "Please fill all fields")

def view_students():
    output.delete("1.0", tk.END)

    if not student:
        output.insert(tk.END, "No data found")

    else:
        for name, marks in student.items():
            output.insert(tk.END, f"{name} : {marks}\n")

def check_result():
    name = name_entry.get()

    if name in student:

        marks = student[name]

        if marks >= 80:
            result = "Grade A"

        elif marks >= 60:
            result = "Grade B"

        elif marks >= 40:
            result = "Grade C"

        else:
            result = "Fail"

        messagebox.showinfo("Result", f"{name} got {result}")

    else:
        messagebox.showerror("Error", "Student not found")

def delete_student():
    name = name_entry.get()

    if name in student:
        del student[name]
        save_data()

        messagebox.showinfo("Success", "Student Deleted")

    else:
        messagebox.showerror("Error", "Student not found")

# Main Window
root = tk.Tk()

root.title("Student Management System")
root.geometry("500x500")

# Labels
tk.Label(root, text="Student Name").pack()

# Entry Box
name_entry = tk.Entry(root, width=30)
name_entry.pack()

tk.Label(root, text="Marks").pack()

marks_entry = tk.Entry(root, width=30)
marks_entry.pack()

# Buttons
tk.Button(root, text="Add Student", command=add_student).pack(pady=5)

tk.Button(root, text="View Students", command=view_students).pack(pady=5)

tk.Button(root, text="Check Result", command=check_result).pack(pady=5)

tk.Button(root, text="Delete Student", command=delete_student).pack(pady=5)

# Output Box
output = tk.Text(root, height=10, width=40)
output.pack(pady=10)

# Run GUI
root.mainloop()
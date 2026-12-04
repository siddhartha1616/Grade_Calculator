import csv
import tkinter as tk
from tkinter import messagebox, ttk


def load_students():
     students = []
     try:
          with open("students.csv", "r", newline="") as file:
               reader = csv.DictReader(file)
               for student in reader:
                    marks = [
                         int(student["Python"]),
                         int(student["Math"]),
                         int(student["English"]),
                    ]
                    average = sum(marks) / len(marks)

                    if average >= 90:
                         grade = "A+"
                    elif average >= 80:
                         grade = "A"
                    elif average >= 70:
                         grade = "B"
                    elif average >= 60:
                         grade = "C"
                    elif average >= 50:
                         grade = "D"
                    else:
                         grade = "F"

                    result = "PASS" if average >= 50 else "FAIL"
                    students.append({
                         "name": student["Name"],
                         "average": average,
                         "grade": grade,
                         "result": result,
                    })
     except FileNotFoundError:
          messagebox.showerror("Error", "students.csv file not found!")
     return students


def show_results():
     for item in table.get_children():
          table.delete(item)

     students = load_students()
     students.sort(key=lambda student: student["average"], reverse=True)
     for student in students:
          table.insert("", "end", values=(
               student["name"],
               f"{student['average']:.2f}",
               student["grade"],
               student["result"],
          ))

     if students:
          average = sum(student["average"] for student in students) / len(students)
          stats.config(
               text=f"Total students: {len(students)} | Class average: {average:.2f}"
          )
     else:
          stats.config(text="No students records found.")


root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("750x500")
root.configure(bg="#dedeeb")

tittle = tk.Label(
     root,
     text="Student Grade Calculator",
     font=("Arial", 22, "bold"),
     bg="#dedeeb" ,
        fg="white"
)
tittle.pack(pady=20)  

stats = tk.Label(
     root,
     text="Click show results",
     font=("Arial", 13),
     bg="#dedeeb",
     fg="white"
)
stats.pack(pady=10)
columns = ("Name", "Average", "Grade", "Result")
table = ttk.Treeview(
     root, columns=columns, 
     show="headings",
     height=12
     )
for column in columns:
     table.heading(column, text=column)
     table.column(column, anchor="center", width=150)
     table.pack(pady=20, padx=20, fill="x")
     button = tk.Button(
          root,
            text="Show Results",
            command=show_results,
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=10,
     )
button.pack(pady=10)
root.mainloop()
     



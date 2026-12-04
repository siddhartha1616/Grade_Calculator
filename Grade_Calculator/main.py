import csv
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
                            
with open("students.csv","r") as file:
     reader = csv.DictReader(file)

     for student in reader:
         marks = [
            int(student["Python"]),
            int(student["Math"]),
            int(student["English"]),
            ]
         average = sum(marks)/len(marks)
         grade = calculate_grade(average)

         print("\nstudent:", student["Name"])
         print("Average:", round(average,2))
         print("grade;",grade)
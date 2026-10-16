import os
from openpyxl import load_workbook

file_name = "students.xlsx"

def view_student():
    if not os.path.exists(file_name):
        print("No students Available")
        return
    
    work_book = load_workbook(file_name)
    sheet = work_book.active
    
    if sheet.max_row <= 1:
        print("No students Available")
        return
    

    for row in sheet.iter_rows(min_row=2, values_only=True):

        student_id = row[0]
        first_name = row[1]
        last_name = row[2]
        age = row[3]
        course = row[4]
        grade = row[5]

        student_name = f"{first_name} {last_name}"

        print("-" * 30)
        print("-" * 30)
        print(f"ID: {student_id}")
        print(f"Name: {student_name}")
        print(f"Age: {age}")
        print(f"Course: {course}")
        print(f"Grade: {grade}")
        print("-" * 30)

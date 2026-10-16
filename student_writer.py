import os
from openpyxl import Workbook, load_workbook

file_name = "students.xlsx"

def add_student(studentID, first_name,last_name, age, course, grade):

    if not os.path.exists(file_name):

        workbook = Workbook()
        sheet = workbook.active

        sheet.title = "Students"

        sheet["A1"] = "Student ID"
        sheet["B1"] = "First Name"
        sheet["C1"] = "Last Name"
        sheet["D1"] = "Age"
        sheet["E1"] = "Course"
        sheet["F1"] = "Grade"

        workbook.save(file_name)

    workbook = load_workbook(file_name)
    sheet = workbook["Students"]

    row_number = sheet.max_row + 1

    sheet.append([studentID, first_name,last_name, age, course, grade])

    workbook.save(file_name)
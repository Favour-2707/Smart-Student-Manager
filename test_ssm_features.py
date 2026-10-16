import os
from openpyxl import Workbook, load_workbook

# Excel file name
file_name = "students.xlsx"

# Check if file exists
if not os.path.exists(file_name):

    # Create workbook
    workbook = Workbook()

    # Select active sheet
    sheet = workbook.active

    # Rename sheet
    sheet.title = "Students"

    # Create column headers
    sheet["A1"] = "Student ID"
    sheet["B1"] = "First Name"
    sheet["C1"] = "Surname"
    sheet["D1"] = "Date of Birth"

    # Save workbook
    workbook.save(file_name)

    print("Excel file created successfully!")

# Load existing workbook
workbook = load_workbook(file_name)
sheet = workbook["Students"]

# Get user input
first_name = input("Enter first name: ")
surname = input("Enter surname: ")
dob = input("Enter date of birth (YYYY-MM-DD): ")

# Generate automatic student ID
row_number = sheet.max_row + 1
student_id = f"ST{row_number - 1:03}"

# Add data
sheet.append([student_id, first_name, surname, dob])

# Save workbook
workbook.save(file_name)

print("Student added successfully!")
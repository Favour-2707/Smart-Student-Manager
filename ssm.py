from colorama import Fore, Style
import sys
from student_writer import add_student
from student_reader import view_student

options_list = ["1","2","3","4","5","6"]


while True:
    print(
        "======================================================",
        f"================={Fore.GREEN + Style.BRIGHT} STUDENT MANAGER v1.0 {Style.RESET_ALL}===============", 
        "======================================================", 
        "1. Add Student",
        "2. View All Students",
        "3. Search Student",
        "4. Delete Student",
        "5. Show Statistics",
        "6. Exit", sep="\n"
    )

    option = input("OPTION: ")

    if option == "6":
        sys.exit("CLOSED SUCCESSFULLY!!")
    if option == "1":
        
        while True:
            print(
            "======================================================",
            f"========================{Fore.GREEN + Style.BRIGHT} ADD STUDENT {Style.RESET_ALL}==============", 
            "======================================================",
            "Please fill the details Below", sep="\n" )

            student_ID= input("Student ID: ").strip()
            first_name = input("First Name: ").lower().strip()
            last_name = input("Last Name: ").lower().strip()
            age= input("Age: ")
            course = input("Course: ")
            grade = input("Grade: ")

            
            add_student(student_ID,first_name,last_name,age,course,grade)
            print("Student added Successfull")
            break

    if option == "2":
        print(
            "======================================================",
            f"=========================={Fore.GREEN + Style.BRIGHT} STUDENT LIST {Style.RESET_ALL}===============", 
            "======================================================", sep="\n" )
        
        view_student()

    elif option in options_list:
        break
    else:
        print("PLEASE PUT THE RIGHT OPTIONS!!")
        continue


                
    



    



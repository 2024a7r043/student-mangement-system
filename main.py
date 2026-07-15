from manager import StudentManager

def menu():
    manager = StudentManager()

    while True:
        print("""
# ==============================
#  Student Management System
# ==============================
1. Add Student
2. View Students
3. Search Student
4. Update Marks
5. Delete Student
6. Show Topper
7. Exit
""")
        choice = input("Enter your choice: ")

        if choice == "1":
            roll_no = int(input("Enter Roll No: "))
            name = input("Enter Name: ")
            marks = int(input("Enter Marks: "))
            manager.add_student(roll_no, name, marks)
            
            
            
            
            
            
            

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            roll_no = int(input("Enter Roll No: "))
            manager.search_student(roll_no)

        elif choice == "4":
            roll_no = int(input("Enter Roll No: "))
            new_marks = int(input("Enter New Marks: "))
            manager.update_marks(roll_no, new_marks)

        elif choice == "5":
            roll_no = int(input("Enter Roll No: "))
            manager.delete_student(roll_no)

        elif choice == "6":
            manager.show_topper()

        elif choice == "7":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()

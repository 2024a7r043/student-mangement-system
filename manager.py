from student import Student

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, roll_no, name, marks):
        # Check uniqueness
        for s in self.students:
            if s.roll_no == roll_no:
                print("Error: Roll Number must be unique!")
                return
        if not (0 <= marks <= 100):
            print("Error: Marks must be between 0 and 100!")
            
            
            
            
            
            return
        self.students.append(Student(roll_no, name, marks))
        print("Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
        for s in self.students:
            print(s)

    def search_student(self, roll_no):
        for s in self.students:
            if s.roll_no == roll_no:
                print(s)
                return
        print("Student Not Found")

    def update_marks(self, roll_no, new_marks):
        for s in self.students:
            if s.roll_no == roll_no:
                if 0 <= new_marks <= 100:
                    s.marks = new_marks
                    print("Marks Updated Successfully")
                else:
                    print("Error: Marks must be between 0 and 100!")
                return
        print("Student Not Found")

    def delete_student(self, roll_no):
        for s in self.students:
            if s.roll_no == roll_no:
                self.students.remove(s)
                print("Student Deleted Successfully")
                return
        print("Student Not Found")

    def show_topper(self):
        if not self.students:
            print("No students available.")
            return
        topper = max(self.students, key=lambda s: s.marks)
        print("Topper:")
        print(topper)
 
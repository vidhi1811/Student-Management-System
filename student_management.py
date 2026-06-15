import json

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for s in self.students:
            if s.student_id==student.student_id:
                print("Error: Student ID already exists!")
                return
        self.students.append(student)
        print("Student added successfully.")

    def list_students(self):
        if len(self.students)==0:
            print("No student record found.")
            return
        
        print("\n{:<10} {:<20} {:<10}".format(
        "ID", "Name", "Grade"))

        print("-" * 40)
        for student in self.students:
            print("{:<10} {:<20} {:<10}".format(
            student.student_id,
            student.name,
            student.grade))
            
    def update_student(self,student_id,new_name,new_grade):
        for student in self.students:
            if student.student_id== student_id:
                student.name=new_name
                student.grade=new_grade

                print("Student updated successfully")
                return
            
        print("Student not found")

    def delete_student(self,student_id):
        for student in self.students:
            if student.student_id==student_id:
                self.students.remove(student)

                print("Student deleted successfully")
                return
            
        print("Student not found")

    def save_to_file(self):

        data = []

        for student in self.students:
            data.append({
                "student_id": student.student_id,
                "name": student.name,
                "grade": student.grade
            })

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Records saved successfully.")

    def load_from_file(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["grade"]
                    )

                    self.students.append(student)

        except FileNotFoundError:
            pass

manager = StudentManager()
manager.load_from_file()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. List Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)
        manager.add_student(student)

    elif choice == "2":
        student_id = input("Enter Student ID to update: ")
        new_name = input("Enter new name: ")
        new_grade = input("Enter new grade: ")

        manager.update_student(student_id, new_name, new_grade)

    elif choice == "3":
        student_id = input("Enter Student ID to delete: ")
        manager.delete_student(student_id)

    elif choice == "4":
        manager.list_students()

    elif choice == "5":
        manager.save_to_file()
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
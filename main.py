class Student:

    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.enroll_course_list = []
        self.__password = password

    def add_enroll_course(self, course):
        self.enroll_course_list.append(course)

        try:
            with open("students.txt", "a") as student_file:
                student_file.write(f"Name : {self.name}, Roll: {self.roll}, Enroll Course :{course.course_name}\n")

                print(f"Successfully {self.name} enrolled {course.course_name} course.")

        except Exception as e:
            print(f"Error adding enroll course to students.txt {e}")


    def get_password(self):
        return self.__password

class Course:
    def __init__(self, course_name):
        self.course_name = course_name

def show_all_students():
    try:
        with open("students.txt", "r") as student_file:
            student_list = student_file.readlines()
            for student in student_list:
                print(student)
    except FileNotFoundError:
        print("There are no students. So Enroll a student to your school first")




# Course Make
course_1 = Course("Learn Python")
course_2 = Course("Learn Django")
course_3 = Course("Learn Database")


# Student Make
Student_1 = Student("Hasin", 1, "@hasinPassword000")
Student_2 = Student("Israk", 2, "@israkPassword111")


# Student Enrolled Courses
Student_1.add_enroll_course(course_1)
Student_2.add_enroll_course(course_2)
Student_1.add_enroll_course(course_2)
Student_2.add_enroll_course(course_1)
Student_1.add_enroll_course(course_3)
Student_2.add_enroll_course(course_3)


# Encapsulation Portion
print("\n-----Encapsulation Portion----")
print(f"Password of {Student_1.name} : {Student_1.get_password()}")
print( f"Password of {Student_2.name} : {Student_2.get_password()}")


# Student Data Show From Files
print("\n-----Student Data Show From File----\n")
show_all_students()


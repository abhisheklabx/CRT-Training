'''base class : a class which inheruts its property to another is called base class or parent class
derived class : a class in ehich properties aew inherited called as derived class ir child class

Types of inherheritance

1. single level inheritance:
syntax --> class derived-class(base-class):'''

class college:
    def college_name(self):
        print("Sipna COET")

class student(college):
    def student_info(self):
        print("Name: Abhishek Thakare")
        print("Branch: AIDS")

obj=student()
obj.college_name()
obj.student_info()
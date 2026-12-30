# Day 2 - Classes and Objects
# From basics.py. All code below is from basics.py, with all original comments kept.
# All sections in this file are commented out in the original, and are kept commented out here.
# Each section is a separate example.

# #classes and objects
# class new:
#     x=10
#     def display(self):
#         print("hello python")


# obj = new()
# obj.display()
# print(obj.x)


#constructor
# class NewClass:
#     def __init__(self):
#         print("Constructor always run first")
#     def show(self):
#         print("welcome to class level programming")

# obj=NewClass()
# obj.show()
# obj1=NewClass()



#parametrized constructor
# class Hod:
#     def __init__(self,name,mobile_no,email_id):
#         self.name=name
#         self.email=email_id
#         self.mobileno=mobile_no

#     def show(self):
#         print("name =",self.name)
#         print("age = ",self.email)
#         print("rollno =",self.mobileno)
# obj= Hod ("Abhishek",20202020,"abishek@gmail.com")
# obj.show()



#instance variable
# class New:
#     def __init__(self):
#         self.a=18

# obj1=New()
# obj2=New()
# obj3=New()
# obj1.a=23
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

#static varibale

# class new:
#     a=10

#     def __init__(self):
#         self.name="Abhishek"

# obj1=new()
# obj2=new()
# obj3=new()
# new.a=50


# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# print(obj1.name)


# #
# class college:
#     collegename="Sipna COET"
#     def __init__(self):
#         self.studentname="Abhishek"

# principle=college()
# teacher=college()
# account=college()

# print("principle=",principle.collegename,"....",principle.studentname)
# print("teacher=",teacher.collegename,"....",teacher.studentname)
# print("account=",account.collegename,"...",account.studentname)
# college.collegename="SCOET"
# principle.studentname="Mandar"
# print("principle=",principle.collegename,"....",principle.studentname)
# print("teacher=",teacher.collegename,"....",teacher.studentname)
# print("account=",account.collegename,"...",account.studentname)


# #static method

# class student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal details=",firstname,lastname)


#     @staticmethod
#     def contact_detail(mobile_no,rollno):
#         print("your contact details=", mobile_no,rollno)

# student.get_personal_detail("abhishek","thakare")
# student.contact_detail(545215,101)



#instance

# class student:
#     def __init__(self):
#         self.s_name="Abhishek"
#         self.s_rollno=13

#     def getdata(self):
#         self.s_mb=258258258


# obj=student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch="AIDS"
# print(obj.__dict__)

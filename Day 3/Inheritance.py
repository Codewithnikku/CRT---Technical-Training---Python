'''
# Single Level Inheritance:
class college:
    coll_name = "Modern college"
    def coll_name(self):
        print("Sipna COET")
    
class Student(college):
    def stud_info(self):
        print("Name: Anuj")
        print("Branch: CSE")
cs = Student()
cs.coll_name()
cs.stud_info()

# Multilevel Inheritance:
class college:
    coll_name = "Modern college"
    def coll_name(self):
        print("Sipna COET")
    
class Student(college):
    def stud_info(self):
        print("Name: Anuj")
        print("Branch: CSE")
        
class Exam(Student):
    def subjects(self):
        print("OOPS in Java")
        print("Python programming")
        print("C - Programming")
cs = Exam()
cs.coll_name()
cs.stud_info()
cs.subjects()

'''


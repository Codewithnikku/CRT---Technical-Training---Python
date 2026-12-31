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

# Multiple Inheritance:
class subject_marks:
    subjm_1 = int(input("Enter subject marks: "))    
    subjm_2 = int(input("Enter subject marks: "))    
    subjm_3 = int(input("Enter subject marks: "))    
    subjm_4 = int(input("Enter subject marks: "))    
    
    
class prac_marks:
    prcm = int(input("Enter practical marks: "))    
    
class Result(subject_marks, prac_marks):
    def total(self):
        if self.subjm_1>=40 and self.subjm_2>=40 and self.subjm_3>=40 and self.subjm_4>=40 and self.prcm>=20:
            print("Sahil is pass")
        else:
            print("Sahil is Fail")
res = Result()
res.total()

class Addition:
    def add(self, a, b):
        self. a = a
        self.b = b
        print(self.a + self.b)  
    
class Subtraction:
        def add(self, a, b):
            self. a = a
            self.b = b  
            print(self.a - self.b)  

    
class Result(Addition, Subtraction):
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
res = Result()
res.add()
res.sub()
'''

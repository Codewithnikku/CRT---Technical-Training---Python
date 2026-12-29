'''
# Constructor and parameterized constructor
class New:
    def __init__(self, name, course, branch, score):
        self.name = name
        self.course = course
        self.branch = branch
        self.score = score
        print(f"I am constructor, {self.name}, {self.course}")
    def display(self):
        print("Hello Python")

obj = New("Sahil", "B.tech", "CSE", 77)
obj.display()
print(f"Name: {obj.name}\nCourse: {obj.course}, Branch: {obj.branch}\nScore: {obj.score}")

obj2 = New("Anuj", "B.Tech", "CSE", 75)
obj2.display()
print(f"Name: {obj2.name}\nCourse: {obj2.course}, Branch: {obj2.branch}\nScore: {obj2.score}")


# Instance Vaariable::
class Variables:
    name = "Anuj"
    lang = "Python"
    probs = 72
    
var = Variables()
var.name = "Sahil"
var.lang = "Java"
var.probs = 75
print(f"Name: {var.name}, Language: {var.lang}, Probs: {var.probs}")

# Static variable:
class Variables:
    x = 21
    def __init__(self):
        self.name = "Anuj"
v = Variables()
s = Variables()
print(v.x, s.x)
Variables.x = 30
print(v.x, s.x)

# Static and Instance Variables:
class College:
    coll_name = "Modern College"
    def __init__(self):
        self.stud_name = "Anuj"

principal = College()
teacher = College()
accountant = College()

print("Principaal: ", principal.coll_name)  
print("Teacher: ", teacher.coll_name)  
print("Accountant: ", accountant.coll_name)  

College.coll_name = "HBD"
principal.stud_name = "Sahil"
print("Principaal: ", principal.coll_name,principal.stud_name)  
print("Teacher: ", teacher.coll_name, teacher.stud_name)  
print("Accountant: ", accountant.coll_name, accountant.stud_name) 

# Static method
class Student:
    @staticmethod
    def pers_det( f_name, l_name):
        print("First Name:", f_name)
        print("last Name:", l_name)
    @staticmethod
    def cont_det( mob_no, roll_no):
        print("Mob No:", mob_no)
        print("Roll No:", roll_no)
        
Student.pers_det("Anuj", "Decoded")
Student.cont_det(9067448297, 110)
 
# Declearing a Instance variabke outside the class by using object
class Student:
    def __init__(self): # Constructor
        self.s_name = "Anuj"
        self.s_roll = 110 # Declearing a instance varible inside a class 
        
    def get_data(self):
        self.s_mb = 2468135700 # Declearing a instance varible inside a class 
        
obj = Student()
obj.get_data()
del obj.s_mb
obj.s_branch = "CS" # Adding Instance variable by using object
print(obj.__dict__)

'''


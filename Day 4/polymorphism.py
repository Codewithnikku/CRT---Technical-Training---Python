'''

class Method_overloading:
    def add(self, a):
        print(a)
    
    def add(self, a, b):
        print(a+b)
    
    def add(self, a, b, c):
        print(a+b+c)
obj = Method_overloading()
obj.add(10)
obj.add(10, 20)
obj.add(10, 20, 30)


class Constructor_overloading:
    def __init__(self):
        print()
    
    def __init__(self, a):
        print(a"Passing Single Arguments")
    
    def __init__(self, a, b):
        print(a"Passing Two Arguments")
obj = Constructor_overloading()
obj.add()
obj.add(21)
obj.add(2, 1)

# Prob Operator Overloading
class Deposit:
    def __int__(self, cash):
        self.cash = cash

dep_1 = Deposit(1000)
dep_2 = Deposit(2000)

print(dep_1 + dep_2)

# Magic Method solution
class Deposit:
    def __init__(self, cash):
        self.cash = cash
    def __add__(self, other):
        return self.cash + other.cash

dep_1 = Deposit(10000)
dep_2 = Deposit(21000)
print("Total deposit: ", dep_1 + dep_2)

# Method Overriding:
class RBI:
    def home_loan_ROI(self):
        print("HomeLoan Rate of Intrest")
    def car_loan(self):
        print("car Loan Rate of Intrest")

class SBI(RBI):
    def home_loan_ROI(self):
        print("Home Loan Rate of Intrest")
    
sbi = SBI()
sbi.home_loan_ROI()
sbi.car_loan()

# Method Overriding Super method:
class RBI:
    def home_loan_ROI(self):
        print("HomeLoan Rate of Intrest")
    def car_loan(self):
        print("car Loan Rate of Intrest")

class SBI(RBI):
    def home_loan_ROI(self):
        print("Home Loan Rate of Intrest")
        super().home_loan_ROI() 
    
sbi = SBI()
sbi.home_loan_ROI()
sbi.car_loan()

# Constructor Overriding:
class Father:
    def __init__(self):
        print("I am already at breakfast table")
    
class Child(Father):
    def __init__(self):
        print("I will be late for breakfast")
        super().__init__()
    
c = Child()

'''


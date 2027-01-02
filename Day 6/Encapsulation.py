'''
# Encapsulation:
class Base:
    def __init__(self):
        self.a = "Anuj"
        self._c = "Sahil"
        
class Derived(Base):
    def __init__(self):
        Base.__init__(self)
        # print(self.a)
        # print(self.c)
        
# d = Derived()````````````````````````
# print(d._a)
# print(d.__c)

b = Base()
print(b.a)
print(b.__C)


# Encapsulation By Method
class RBI:
    def public_policy(self):
        print("Public Policy of RBI")
    def __private_policy(self):
        print("Private Policy of RBI")
        
class SBI(RBI):
    def __init__(self):
            RBI.__init__(self)
    def calling_public_Method(self):
        self.public_policy()
    def calling_private_Method(self):
        self.__private_policy()
        
sbi = SBI()
# sbi.calling_public_Method()
# sbi.calling_private_Method()

sbi.public_policy()
sbi.__private_policy()

# rbi = RBI()
# rbi.public_policy()
# rbi.__private_policy()

'''

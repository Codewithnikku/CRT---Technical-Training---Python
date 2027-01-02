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
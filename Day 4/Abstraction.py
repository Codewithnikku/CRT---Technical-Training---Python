''' 
from abc import ABC, abstractmethod
class H4C(ABC):
    @abstractmethod
    def training(self):
        pass
    
    def placement(self):
        pass
class Sahil(H4C):
    def training(self):
        print("Python, Java")
    
    def placement(self):
        print("Java Fullstack")
class Hemant(H4C):
    def training(self):
        print("Kotlin, Java springboot")
    
    def placement(self):
        print("Android Developement")

s = Sahil()
s.training()
s.placement()

h = Hemant()
h.training()
h.placement()

'''

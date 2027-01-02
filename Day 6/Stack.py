# Stack Using List:
import sys

class Stack:
    def __init__(self, data):
        self.stack_size = data
        self.stack = []

    def isFull(self):
        if self.stack_size == len(self.stack):
            return True
        else:
            return False

    def isEmpty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False

    def push(self, data):
        if self.isFull():
            print("Stack is Full")
        else:
            self.stack.append(data)
            print(f"{data} is pushed to stack")

    def display(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.stack)

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            popped_element = self.stack.pop()
            print(f"{popped_element} is popped from stack")

    def peek(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(f"Top element: {self.stack[-1]}")
    
    def delete_stack(self):
        self.stack = []
        print("stack Deleted")
    


size = int(input("Enter size of stack: "))
s_obj = Stack(size)

while True:
    print("1. Push\n2. Pop\n3. Display\n4. Peek\n5. isFull\n6. Delete stack\n7. Exit")
    operation = int(input("Enter Operation: "))

    if operation == 1:
        ele = int(input("Enter element to push: "))
        s_obj.push(ele)
    elif operation == 2:
        s_obj.pop()
    elif operation == 3:
        s_obj.display()
    elif operation == 4:
        s_obj.peek()
    elif operation == 5:
        print(s_obj.isFull())
    elif operation == 6:
        print(s_obj.delete_stack())
    elif operation == 7:
        print("Exiting")
        break
    else:
        print("Invalid operation")

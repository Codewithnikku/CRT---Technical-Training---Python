'''


import sys

def add():
    a = int(input("Enter First value: "))
    b = int(input("Enter Second value: "))
    print("Result: ", a+b)
def sub():
    a = int(input("Enter First value: "))
    b = int(input("Enter Second value: "))
    print("Result: ", a-b)
def mul():
    a = int(input("Enter First value: "))
    b = int(input("Enter Second value: "))
    print("Result: ", a*b)
def div():
    a = int(input("Enter First value: "))
    b = int(input("Enter Second value: "))
    print("Result: ", a/b)

while True:
    print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Exit")
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        add()    
    elif choice == 2:
        sub()    
    elif choice == 3:
        mul()    
    elif choice == 4:
        div()
    elif choice == 5:
        sys.exit()

# Sort a dictionary by key or value.
di_ct = {'C': 3, 'B': 2, 'A': 1}


def sort_dict_by_key(dictionary):
    return dict(sorted(dictionary.items()))


def sort_dict_by_value(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: item[1]))


print(sort_dict_by_key(di_ct))
print(sort_dict_by_value(di_ct))

# Remove all elements from a dictionary.
dic_ct = {'A': 1, 'B': 2, 'C': 3}
dic_ct.clear()
print(dic_ct)

# Count values that are not None.
dic_ct = {'A': None, 'B': 2, 'C': 3, 'D': None}
count = sum(value is not None for value in dic_ct.values())
print(count)
        
# Reverse the order of dictionary items:
dic_ct = {'A': 1, 'B': 2, 'C': 3}
di_ct_sorted = dict(reversed(dic_ct.items()))

# Swap dictionary keys and values (values should be unique):
di_ct_reversed = {value: key for key, value in dic_ct.items()}
        
'''


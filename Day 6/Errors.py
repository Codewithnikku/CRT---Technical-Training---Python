'''
# Sntax 1:
a = int(input("Enter value of A: "))
b = int(input("Enter value of B: "))
try:
    print(a/b)
except:
    print("Division by zero is not allowed")
finally:
    print("Done...")

# Syntax with predefined classException
a = int(input("Enter value of A: "))
b = int(input("Enter value of B: "))
try:
    print(a/b)
except ZeroDivisionError:
    print("Division by zero is not allowed")
finally:
    print("Done...")

# Syntax with predefined classException aliasing
a = int(input("Enter value of A: "))
b = int(input("Enter value of B: "))
try:
    print(a/b)
except ZeroDivisionError as e:
    print("Division by zero is not allowed")
    print(e)
finally:
    print("Done...")
    
# Syntax with Multiple predefined classException at once:
try:
    a = int(input("Enter value of A: "))
    b = int(input("Enter value of B: "))
    print(a/b)
except (ZeroDivisionError, ValueError):
    print("Division by zero is not allowed and check your input.")
finally:
    print("Done...")
    
# Syntax with Multiple predefined classException 
try:
    a = int(input("Enter value of A: "))
    b = int(input("Enter value of B: "))
    print(a/b)
except ZeroDivisionError as e:
    print("Division by zero is not allowed")
    print(e)
except ValueError as v:
    print("Invalid input")
    print(v)
finally:
    print("Done...")
    

# Syntax Default exception:
try:
    a = int(input("Enter value of A: "))
    b = int(input("Enter value of B: "))
    print(a/b)
except (ZeroDivisionError, ValueError):
    print("Division by zero is not allowed and check your input.")
except:
    print("Defaule exception...")
finally:
    print("Done...")
'''

# Nested tyr except:
try:
    a = int(input("Enter value of A: "))
    b = int(input("Enter value of B: "))
    try:
        print(a/b)
    except ZeroDivisionError as z:
        print(z)        
except:
    print("Defaule exception...")
finally:
    print("Done...")

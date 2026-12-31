'''
# p1:
for i in range(1, 4):
    for j in range(1, 4):
        print(, end=" ")
    print()

# p2
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(i, end=" ")
    print()
    
# p3:
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(chr(64+i), end=" ")  <--- For small alphbets change 64 to 96
    print()

# p4:
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(n+1-j, end=" ")
    print()
    
# p5:
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, 1+i):
        print("*", end=" ")
    print()

# p6:
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, 1+i):
        print(chr(64+i), end=" ")   # <--- For small alphbets change 64 to 96
    print()
    
# p7
n = int(input("Enter n: "))
for i in range(1, n+1):
    for j in range(1, n+2-i):
        print(chr(65+n-i), end=" ")  # <--- For small alphbets change 64 to 96
    print()
 
# p8
n = int(input("Enter n: "))
for i in range(1, n+1):
    print(" "*(n+i-4), end=" ")
    for j in range(1, n+2-i):
        print('*', end=" ")
    print()
    
for i in range(1, n+1):
    print(" "*(n-i), end=" ")
    for j in range(1, i+1):
        print('*', end=" ")
    print()
    
'''


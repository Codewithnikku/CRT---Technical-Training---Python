''' 
print("Subjects marks: ")

phy = 50
chem = 60
math = 70

print("phy={} chem={} math={} ".format(phy, chem, math))
print("phy={0} chem={1} math={2} ".format(phy, chem, math))
print("phy={x} chem={y} math={z} ".format(x=phy, y=chem, z=math))

total = phy+chem+math
print("Total: ", f"{total}")
print("Roll No=", "7".zfill(4))

n = int(input())
k = int(input())
count = 0
prices = list(map(int, input().split()))
for i in range(n):
    for j in range(i+1, n):
        if abs(prices[i] - prices[j]) == k:
            count += 1
print(count)


for i in range(1, 6):
    if i==3:
        continue
    print(i, 6-i)

s = "Learning Python is very easy !!!"
n = len(s)
i=0
print("Forward Direction")
while i<n:
    print(s[i], end="")
    i+=1
print("\nBackrd Direction")
i=-1
while i>=-n:
    print(s[i], end="")
    i-=1

# Write a program to accept stud_name and marks from the user and creates a dict, also display student marks student name as input

n = int(input("Enter number of students: "))
d = {}
for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter student marks: "))
    
    d[name] = marks
while True:
        name = input("Enter student name to get marks: ")
        marks = d.get(name, -1)
        if marks == -1:
            print("Student Not Found")
        else:
            print(f"Student name: {name}, Marks: {marks}")
        option = input("Do you want to find another student marks Y | N")
        if option == 'N':
            break
print("Thank You")

# Even and Odd Character;
s = input("Enter string: ")
i=0
print("Character at Even Position: ")
while i<len(s):
    print(s[i], end=",")
    i+=2
print()

print("Character at Odd position")
i=1
while i<len(s):
    print(s[i], end=",")
    i+=2

# Maximum and Minimum of matrix row:
mat = [[100, 198, 333, 323],
       [122, 232, 221, 111],
       [223, 565, 245, 764]]

res = []
for i in mat:
    for j in i:
        if max(i) not in res:
           res.append(max(i))
            
print(*res)

'''


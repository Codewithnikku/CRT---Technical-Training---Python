'''
# String Slicing:
name = "Anuj Decoded"
print(name[:])
print(name[:-1])
print(name[0:8:3])
print(name[0:8:3])
print(name[0:5])
print(name[-3])

# String Traversing:
name = "AmujDecoded"
for i in name:
    print(i, end="")

# Remove Duplicates
name = "AnujDecoded"
new_name = ""
for i in name:
    if i not in new_name:
        new_name += i
print(new_name)


# Reverse a string
name = "AnujDecoded"
n = len(name)
rev_name = ""
for i in range(n-1, -1, -1):
    print(name[i], end="")
    

# Palindrome string:
s = "racecar"
if s == s[::-1]:
    print("String is Palindrome")
else:
    print("Not Palidrome string")
    
# Vowels in string:
s = "anujdecoded"
vowel=0
cons = 0
data = ['a', 'e', 'i', 'o', 'u']
for i in s:
    if i in data:
        vowel += 1
    else:
        cons += 1
print(f"Vowels: {vowel}, Consonent: {cons}")

v  = ['a', 'e', 'i', 'o', 'u']
s = input("Enteer string: ")
found = []

for i in s:
    if i in v:
        if i not in found:
            found.append(i)
print("Found vowels: ", found)
print("Unique vowesls: ", len(found), " from the given word: ", s)

'''

# String Functions:
s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())
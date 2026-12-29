'''
# 1] Check for Anagrams:
str_1 = "listen"
str_2 = "silent"

if sorted(str_1) == sorted(str_2):
    print("Strings are Anagrams")
else:
    print("Strings are not Anagrams")
    
# 2] Check for Pangrams:
s = "The quick brow fox jumps over the lazy dog"
alphabets = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True

for ch in alphabets:
    if ch not in s.lower():
        is_pangram = False
        break
    
if is_pangram:
    print("STring is Pangram")
else:
    print("String is not pangram")
    
# String compression:
string = "aaabbcccc"
res = ""
count = 1

for ch in range(1, len(string)):
    if string[ch] == string[ch-1]:
        count += 1
    else:
        res += string[ch-1] + str(count)
        count = 1
res += string[ch-1] + str(count)
print(res)

# Reverse Each word in string:
string = "Anuj decoded"
words = string.split()
rev_str = []

for word in words:
    rev_str.append(word[::-1])
res = " ".join(rev_str)
print(res)

'''

# Cont Occurences of substring:
string = "abababab"
sub = "ab"

count = 0
for i in range(len(string) - len(sub) + 1):
    if string[i:i+len(sub)] == sub:
        count += 1
print("Occurences: ", count)
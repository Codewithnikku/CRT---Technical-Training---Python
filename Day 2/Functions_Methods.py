'''

def arithmetic(val_1, val_2):
    add = val_1 + val_2
    sub = val_1 - val_2
    mul = val_1 * val_2
    div = val_1 / val_2
    
    return add, sub, mul, div

val_1 = int(input("Enter Value: "))
val_2 = int(input("Enter Value: "))
res = arithmetic(val_1, val_2)
print(f"Result: ", res)

# Argument Types:

# Positional Argument:
def info(f_name, l_name):
    print(f_name)
    print(l_name)
info("Anuj", "Decoded")

# Keyword Argument:
def info(f_name, l_name):
    print(f_name)
    print(l_name)

f_name = "Sahil"
l_name = "Onkar"
info(f_name, l_name)

# Default Argument:
def city_name(city="Amravati"):
    print(city)

city_name("Nagpur")
city_name("Pune")
city_name()

'''

# Variable length argument or Variable number of argument:
def city_name(*city):
    print(city)

city_name("Pune", "Nagpur", "Amravati", "Devli", "Arvi")

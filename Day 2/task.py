'''

days = ["SUnday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

ip = input("Enter day: ")
for day in days:
    if day == "sunday" or day == "saturday":
        ip.lower()
        print("Weekend")
    else:
        print("Working Day")
    
# Note Counter:
ammount = int(input("Enter ammount: "))
print("100s Notes: ", ammount//100)
print("50s Notes: ", (ammount%100)//50)
print("20s Notes: ", ((ammount%100)%50)//20)
print("10s Notes: ", (((ammount%100)%50)%20)//10)
print("5s Notes: ", ((((ammount%100)%50)%20)%10)//5)
print("2s Notes: ", (((((ammount%100)%50)%20)%10)%5)//2)
print("1s Notes: ", ((((((ammount%100)%50)%20)%10)%5)%2)//1)

 '''   

# WAP to check one char and check that entered char is upper, is lower, digit, special symbol and acc. to that display proper message.

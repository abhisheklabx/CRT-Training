# Day 2 - Conditionals and Input
# From basics.py. All code below is from basics.py, with all original comments kept.
# The weekend, change calculation sections are commented out in the original, and are kept commented out here.
# The character check at the end is the only live code in basics.py, and is kept live here.
# Each section is a separate example.

#wap to enter day name and check it is weekend or working day

# weekend="sunday","saturday",

# day=input("Enter day:")
# days=day.lower()

# if days in weekend:
#     print("Its Weekend, Enjoy!")

# else:
#     print("Working Day, Go on work")


#wap for change calculation with respect to total ammount

# ammount=int(input("Enter ammmount to withdrow :"))

# print("100 Notes= ",ammount//100)
# print("50 Notes= ", (ammount%100)//50)
# print("20 Notes= ",((ammount%100)%50)//20)
# print("10 Notes= ", (((ammount%100)%50)%20)//10)
# print("5 Notes= ",(((ammount%100)%50)%20)%10//5)
# print("2 Notes=", ((((ammount%100)%50)%20%10)%5)//2)
# print("1 Notes=", (((((ammount%100)%50)%20%10)%5)%2)//1)


#write a program to accept any one character Check that enter character is uppercase, lower case, digit, specials symbols and according to that display proper message.

letter=input("Enter one character :")

if letter==letter.isupper():
    print("Uppercase")
elif letter==letter.islower():
    print("Lowercase")
elif letter==letter.isalnum():
    print("Symbol")
else:
    print("Number")

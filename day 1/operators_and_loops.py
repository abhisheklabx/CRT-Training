# Day 1 - Operators and Loops
# Topics: list comparison with == and !=, arithmetic with BODMAS,
# and for loops with range() to print multiplication tables.
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example.

# --- From 22.py: Comparing lists with == and != ---
x=['a','b','c']
y=['a','b','c']
z=[1,2,3,4]
print(x==y)
print(x==z)
print(x!=y)

# --- From 23.py: Arithmetic with BODMAS ---
#BODMAS
a=50
b=60
c=70
d=70   

print((a+b)*c/d)
print((a-b)*(c/d))
print((a+b)*(c-d))

# --- From 24.py: for loops and range() - multiplication tables ---
for i in range(1,11):
    print(i*2, i*3, i*4, i*5, i*6, i*7, i*8, i*9, i*10)

print("")
      
for i in range(1,11):
    print(i*11, i*12, i*13, i*14, i*15, i*16, i*17, i*18, i*19, i*20)


for i in range(1,11,2):
    print(i)

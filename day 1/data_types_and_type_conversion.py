# Day 1 - Data Types and Type Conversion
# Topics: type() of int, float, str and bool, id() of variables,
# and converting between float, int, str, complex and bool.
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example.

# --- From 18.py: type() of different data types ---
var=23
pi=3.14
name="Abhishek"
status=True
print(type(var))
print(type(pi))
print(type(name))
print(type(status))

# --- From 19.py: id() of variables with the same value ---
math=50
chem=50
phy=50
english=60

print(id(math))
print(id(chem))
print(id(phy))
print(id(english))

# --- From 20.py: Type conversion ---
print(float("4.22"))
print(float(4))
print(int(4.22))
print(str(10))
print(complex(4))
print(complex(4, 5))
print(complex(4.5, 5.5))
print(complex("4.5+5.5j"))
print(complex("4.5+5.5j").real)
print(complex("4.5+5.5j").imag)
print(bool())
print(bool(-1))
print(bool("Abhishek"))

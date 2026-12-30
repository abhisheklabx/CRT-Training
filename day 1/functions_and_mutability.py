# Day 1 - Functions and Mutability
# Topics: passing a value vs a list to a function, the mutable default
# argument trap, and recursion (Fibonacci).
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example.

# --- From 6.py: Passing an int and a list to a function ---
def func(value, values):
    var=1
    values[0]=44

t=3
v=[1,2,3]

func(t,v)
print(t,v[0])

#v value changes to 44 at index 0 but t value remains same as 3 because it is passed by value and print as it is

# --- From 8.py: Mutable default argument in a function ---
def f(i,values=[]):
    values.append(i)
    print(values)

f(1)
f(2)
f(3)

# --- From 25.py (second part): Fibonacci using recursion ---
# Note: the original code in 25.py was missing a colon after def calculate(n) - kept as it was.
def calculate(n)
    if n<=1:
        return n
    return calculate(n-1)+calculate(n-2)

print(calculate(5))

# Day 1 - Conditionals and Input
# Topics: input(), strip(), if-elif-else, and checking eligibility
# from marks and percentage.
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example.

# --- From 21.py: if-elif-else with input ---
programming=input("Enter your programming language: ")
p_name=programming.strip()
if p_name=="Python":
    print(p_name)
elif p_name=="Java":
    print(p_name)
elif p_name=="C++":
    print(p_name)
else:
    print("Wrong Programming Language")

# --- From 25.py (first part): Total marks, percentage and eligibility ---
paper1=int(input("Enter marks for paper 1: "))
paper2=int(input("Enter marks for paper 2: "))
paper3=int(input("Enter marks for paper 3: "))

total_marks=paper1+paper2+paper3
percentage=(total_marks/300)*100

print("Total Marks:", total_marks)
print("Percentage:", percentage)

gender=input("Enter your gender (M/F): ")

if gender== "M" and percentage>=65:
    print("You are Eligible")
else:
    print("You are Not Eligible")

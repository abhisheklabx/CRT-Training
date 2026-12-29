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


def calculate(n)
    if n<=1:
        return n
    return calculate(n-1)+calculate(n-2)

print(calculate(5))
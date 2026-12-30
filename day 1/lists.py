# Day 1 - Lists
# Topics: common elements, counting consecutive 1s, rotating a list,
# slicing, 2D lists, shifting, and list aliasing vs copying.
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example - variables are reused between sections.

# --- From 1.py: Common elements in three lists ---
A=[1,2,3]
B=[2,3,4]
C=[3,4,5]

for i in A:
    if i in B and i in C:
        print(i)

# --- From 2.py: Count consecutive 1s ---
A=[1,1,0,1,1,1,0,1,1,1,1]
count=0
for i in A:
    if i==1:
        count+=1    
    else:
        count=0

print(count)

# --- From 3.py: Rotate a list by k positions ---
arr = [1, 2, 3, 4, 5]
k = 2
k = k % len(arr)

result = arr[-k:] + arr[:-k]

print("Rotated Array:", result)

# --- From 4.py: Replace every 2nd element using slicing ---
a=[1,2,3,4,5,6,7,8,9]
a[::2]=[10,20,30,40,50]
print(a)

#select every 2nd number

# --- From 5.py: Reverse slicing ---
a=[1,2,3,4,5]
print(a[3:0:-1])
#start from 3 to 0  and in reverse order ie -1

# --- From 7.py: Pop the last element of each row in a 2D list ---
arr=[[1,2,3,4],
     [4,5,6,7],
     [8,9,10,11,],
     [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())

# --- From 9.py: Shift a list left by one position ---
arr=[1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1]=arr[i]
for i in range(0,6):
    print(arr[i],end=" ")

# --- From 10.py: List aliasing vs copying ---
fruit_list1 = ['Apple', 'Berry', 'Cherry', 'Papaya']

fruit_list2 = fruit_list1
fruit_list3 = fruit_list1[:]

fruit_list2[0] = 'Guava'
fruit_list3[1] = 'Kiwi'

# List aliasing
sum = 0

for ls in (fruit_list1, fruit_list2, fruit_list3):
    if ls[0] == 'Guava':
        sum += 1

    if ls[1] == 'Kiwi':
        sum += 20

print(sum)

# Day 1 - Dictionaries
# Topics: tuple keys, accessing keys, counting with a dictionary,
# int vs string vs float keys, and sorting a dictionary by keys.
# All code below is moved from the numbered files in day 1, with their original comments kept.
# Each section is a separate example - variables are reused between sections.

# --- From 11.py: Dictionary with tuple keys ---
a={(1,2):1,(2,3):2,(4,5):3}
print(a[(4,5)])

# --- From 12.py: Accessing a dictionary key ---
a={'a':1,'b':2,'c':3}
print(a['a','b'])  

#at a time only one key ca be accessed in dictionary

# --- From 13.py: Counting with a dictionary (keys are case-sensitive) ---
fruit={}
def addone(index):
    if index in fruit:
        fruit[index] += 1
    else:
        fruit[index] = 1

addone('Apple')
addone('Banana')    
addone('apple')

print(len(fruit))

# --- From 14.py: int key vs string key in a dictionary ---
arr={}
arr[1]=1
arr['1']=2
arr[1]+=1
print(arr)
sum=0
for k in arr:
    sum+=arr[k]
print(sum)

# --- From 15.py: 1 and 1.0 are the same dictionary key ---
mydict={}
mydict[1]=1
mydict['1']=2
mydict[1.0]=4
print(mydict)

sum=0
for k in mydict:
    sum+=mydict[k]
print(sum)

# --- From 16.py: Dictionary with tuple keys, sum of values ---
mydict={}
mydict[(1,2,4)]=8
mydict[(4,2,1)]=10
mydict[(1,2)]=12

sum=0
for k in mydict:
    sum+=mydict[k]
print(sum)
print(mydict)

# --- From 17.py: Print dictionary values in sorted key order ---
dict={'c':97, 'a':96, 'b':98}
for _ in sorted(dict):
    print(dict[_])

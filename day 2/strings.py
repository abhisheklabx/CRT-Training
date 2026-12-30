# Day 2 - Strings
# From basics.py. All code below is from basics.py, with all original comments kept.
# Most sections in this file are commented out in the original, and are kept commented out here.
# Each section is a separate example.

# name = "AbhishekThakare"

#indexing

# print(name[:])
# print(name[1:])
# print(name[:-1])
# print(name[0:6:3])  
# print(name[:5]) 
# print(name[-2])


#for loop

# for i in name:
#     print(i, end="")




#duplicate character remove

# newname=""

# for i in name:
#     if i not in newname:
#         newname += i

# print(newname)



# reverse string
# N= len(name)
# for i in range(N-1,-1,-1):
#     print(name[i],end="")



# #palandrom check
# name1='racecar'
# if name1==name1[::-1]:
#     print("Palindrome string")
# else:
#     print("Not palindrome string")


#check vowel in string
# vowel =0
# consonant =0
#data=['a','e','i','o','u']
# value="abhishek"


# for i in value:
#     if i in data:
#         vowel +=1
#     else:
#         consonant +=1

# print("Vowel count:",vowel)
# print("Consonant count:",consonant)



# w="abhishekthakare"
# found=[]
# for i in w:
#     if i in data:+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++:
#         found.append(i)

# print("vowel found=",found)
# print("unique vowel",len(found))



# message = input("Enter")
# count=0

# for i in message:
#     if not i.isalnum:
#         count +=1

# print(count)



# #check character
# message = input("Enter: ")
# count = 0

# for i in message:
#     if not i.isalnum():
#         count += 1

# print(count)


#Question: Write a program to count the number of occurrences of a substring in a given string.
#Write a program to compress a string by replacing consecutiv characters with their counts


#cases
# s="Python is HIGH Level programming Language"

# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

#array

# array=[5,6,3,7,4,6]
# max=min=array[0]
# for i in range(len(array)-1):
#     if array[i]>max:
#         max=array[i]
#     if array[i]<min:
#         min=array[i]

# print(max)
# print(min)


#list
# mylist=[2,6,3,8,9,7]

# mylist.sort()
# print(mylist)
# print(mylist[-2])




#remove duplicates from unsorted array

# mylist=[3,2,3,1,2,4]
# newlist=[]

# for i in mylist:
#     if i not in newlist:
#         newlist.append(i)

# print(newlist)


# #count positive and negative numbers

# mylist=[3,-2,7,-1,0,5,-4]

# countp=0
# countn=0
# count0=0

# for i in mylist:
#     if i >0:
#         countp+=1

#     elif i<0:
#         countn+=1
#     else:
#         count0+=1

# print("Positive =",countp)
# print("Negative =",countn)
# print("Zeros =",count0)



#NESTED LOOP

# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end=" ")
#     print()

    

#nested loop
# # n=int(input("Enter the number of rows: "))

# # for i in range(1,n+1):
# #     for j in range(1,n+1):
# #         print(i,end=" ")
# #     print()



#same

# n=int(input("Enter the number of rows: "))

# for i in range(1,n+1):
#      for j in range(1,n+1):
#          print(chr(64+i),end=" ")
#      print()


#same

# n=9

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n+1-i,end=" ")
#     print()


#same

# n=9

# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print('*',end=" ")
#     print()


#same

# n=9

# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print(chr(64+i),end=" ")
#     print()



#same

# n=9

# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(65+n-i),end=" ")
#     print()


#same

n=9

for i in range(1,n+1):
    print(" "*(n-1),end=" ")
    for j in range(1,1+i):
        print(i,end=" ")
    print()
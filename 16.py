mydict={}
mydict[(1,2,4)]=8
mydict[(4,2,1)]=10
mydict[(1,2)]=12

sum=0
for k in mydict:
    sum+=mydict[k]
print(sum)
print(mydict)
mydict={}
mydict[1]=1
mydict['1']=2
mydict[1.0]=4
print(mydict)

sum=0
for k in mydict:
    sum+=mydict[k]
print(sum)
e = input("Enter")
count=0

for i in message:
    if not i.isalnum:
        count +=1

print(count)
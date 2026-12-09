num=[]
count=int(input("Enter the limit"))
for x in range(count):
    n=int(input("Enter the numbers "))
    num.append(n)
hasduplicate=False
for i in range(count):
    for j in range(i+1,count):
        if num[i]==num[j]:
           hasduplicate=True
           break
    if hasduplicate:
        break
print(hasduplicate)
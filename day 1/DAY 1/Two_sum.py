num=[]
count=int(input("Enter the limit"))
for x in range(count):
    n=int(input("Enter the numbers "))
    num.append(n)
target=int(input("Enter the target"))
for i in range(count):
    for j in range(i+1,count):
        if num[i] + num[j]==target:
            print (i,j)
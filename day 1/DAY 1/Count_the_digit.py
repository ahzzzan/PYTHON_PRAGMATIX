n=int(input("Enter the number"))
count=0
temp=0
s=n
while n>0:
    temp=n%10
    if temp!=0 and s%temp==0:
        count+=1
    n//=10
print(count)
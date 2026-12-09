num=int(input("Enter the number"))
while num>=10:
    total=0
    while num>0:
        lastDigit=num%10
        total+=lastDigit
        num//=10
    num=total
print(num)
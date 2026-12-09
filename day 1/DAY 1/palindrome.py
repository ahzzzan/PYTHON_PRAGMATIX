n=int(input("enter number:"));
if n<0:
    print("false:");
temp=n;
rev=0;
while temp>0:
    x=temp%10;
    rev=rev*10+x;
    temp=temp//10;

if rev==n:
    print("true");
else:
    print("false");

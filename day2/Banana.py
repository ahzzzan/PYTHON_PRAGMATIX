n=[]
r=int(input("Enter the number of bunches"))
for x in range(r):
    p=int(input("Enter the number of banana in each bunch"))
    n.append(p)
h=int(input("Enter the hours"))
left=1
right=max(n)
while left<right:
    mid=(left+right)//2
    hours=0
    for bunch in n:
        hours+=(bunch+mid-1)//mid
    if hours<=h:
        right=mid
    else:
        left=mid+1
        
print(left)
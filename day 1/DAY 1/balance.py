n=int(input("enter balance amount:"));
c100=n//100;
n=n%100;

c50=n//50;
n=n%50;

c20=n//20;
n=n%20;

c10=n//10;
n=n%10;

c5=n//5;
n=n%5;

c2=n//2;
n=n%2;

c1=n//1;

maxnotes=c100+c50+c20+c10+c5+c2+c1;
print(maxnotes);
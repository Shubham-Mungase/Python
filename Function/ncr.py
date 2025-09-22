def fact(n):
	f=1
	while n>0:
		f=f*n
		n=n-1
	return (f)
n=int(input("Enter value of n :"))
r=int(input("Enter value of r :"))
f1=fact(n)
f2=fact(n)
f3=fact(n-r)
c=f1/(f2*f3)
print("Ncr =",c)		

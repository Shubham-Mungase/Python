import math
a=int(input("Enter Value of a : "))
b=int(input("Enter Value of b : "))
c=int(input("Enter Value of c : "))
d=b**2-4*a*c
if d>=0:
	r1=(-b+math.sqrt(d))/(2*a)
	r2=(-b-math.sqrt(d))/(2*a)
	print("Root 1 = ",r1)
	print("Root 2 = ",r2)	
else:
	print("Roots are Imagnary")

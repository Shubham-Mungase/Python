import math
a=int(input("Enter number :"))
sq=int(math.sqrt(a))
if sq*sq==a :
	print("Number is Perfect Square")
else :
	print("Number is Not Perfect Square")	
	sq=sq+1
	least=sq*sq-1
	print("Least value to be added=",least)	

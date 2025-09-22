a=[]
n=int(input("Enter the list element :"))
for i in range(0,n):
	val=int(input("Enter value :"))
	a.append(val)
e=[]
o=[]	
for val in a:
	if val%2==0:
		e.append(val)
		#print("Even value :",val)
	else:
		o.append(val)
		print("Odd value :",val)	
print("Even value =",e)
print("Odd value =",o)		

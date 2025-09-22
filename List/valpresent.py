a=[]
n=int(input("Enter the list element :"))
for i in range(0,n):
	val=int(input("Enter value :"))
	#a.insert(i,val)
	a.append(val)
print("List=",a)	
val=int(input("Enter value to be Search : "))
if val in a:
	print("present")
else:
	print("not present")	

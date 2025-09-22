l1=[]
n=int(input("Enter no value of list : "))
for i in range(0,n):
	val=int(input("Enter value:"))
	l1.append(val)
l1.sort()
print("Smallest number : ",l1[0])	

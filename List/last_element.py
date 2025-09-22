l1=[]
l2=[]
n1=int(input("Enter how many values in first list : "))
for i in range(0,n1):
	val=int(input("Enter values : "))
	l1.append(val)
n2=int(input("Enter how many values at end: "))
for i in range(0,n2):
	val=int(input("Enter values : "))
	l2.append(val)
print("Before change = ",l1)
l1[-1:]=l2
print("After change = ",l1)	

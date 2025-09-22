n=int(input("Enter how many value :"))
l1=[]
l2=[]
for i in range(0,n):
	val=int(input("Enter the value :"))
	l1.append(val)
l1.sort()
l2=l1	
l2.reverse()
print(l2)

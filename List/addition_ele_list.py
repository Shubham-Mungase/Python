l1=[]
n=int(input("Enter how many value : "))
for i in range(0,n):
	val=int(input("Enter value : "))
	l1.append(val)
print("List=",l1)	
s=0
for i in l1:
	s=s+i
print("Addition of all element of list : ",s)
		

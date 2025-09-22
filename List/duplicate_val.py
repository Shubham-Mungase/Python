n=int(input("Enter how many values :"))
l=[]
for i in range(0,n):
	val=input("Enter value : ")
	l.append(val)
u_l=[]
for val in l:
	if val not in u_l:
		u_l.append(val)
print("org list ",l)
print("avoid dublicates : ",u_l)			

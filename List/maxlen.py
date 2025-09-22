strlist=[]
l=[]
n=int(input("Enter how many string you want : "))
for i in range(0,n):
	val=input("Enter string : ")
	strlist.append(val)
for str1 in strlist:
	l.append(len(str1))
m=max(l)
i=l.index(m)
print("String with max length: ",strlist[i])		

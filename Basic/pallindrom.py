n=int(input("Enter The Number : "))
temp=n
s=0
while n!=0:
	digit=n%10
	n=n//10
	s=s*10+digit
if temp==s:
	print("Number is pallindrom")
else:
	print("Number is Not Pallindrom")		

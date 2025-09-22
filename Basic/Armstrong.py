n=int(input("Enter no : "))
x=n
s=0
ct=0
#count the no of digit
while n!=0:
	digit=n%10
	n=n//10
	ct=ct + 1
n=x
while n!=0:
	digit=n%10
	n=n//10
	s=n+digit**ct
if x==s:
	print("Number is Armstrong")		
else :
	print("Number is not Armstrong")	

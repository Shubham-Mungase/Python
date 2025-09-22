n=int(input("Enter Number :"))
s=0
while n!=0:
	digit=n%10
	s=s+digit
	n=n//10
print("Addition Number = ",s)	

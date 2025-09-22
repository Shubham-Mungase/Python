n=int(input("Enter Number :"))
s=0
while n!=0:
	digit=n%10
	n=n//10
	s=s*10+digit
print("Rverse Number = ",s)	

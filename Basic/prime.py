n=int(input("Enter number to cheak prime or not :"))
flag=True
for i in range(2,n):
	if n%2==0:
		flag=False
		break;
if flag:
	print("number is prime")
else:
	print("number is not prime")			

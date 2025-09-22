year=int(input("Enter Year : "))
if  year%4==0 and year%100!=0 or year%400==0:
	print("It is Leap year ")
else :
	print("It is Not Leap Year ")	

m1=int(input("Enter Mark of 1st Subject : "))
m2=int(input("Enter Mark of 2st Subject : "))
m3=int(input("Enter Mark of 3st Subject : "))
tmark=m1+m2+m3
per=tmark/3
if per>=70:
	print("Distingction....")
elif per>=60 and per<70:
	print("First Class")	
elif per>=50 and per<60:
	print("Second Class")	
elif per>40 and per<50:
	print("Pass Class")	
else :
	print("Fail")	

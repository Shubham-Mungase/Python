sp=int(input("Enter Total shoping price : "))
if sp>=1000 and sp<2000 :
	dis=sp*10/100
elif sp>=2000 and sp<3000:
	dis=sp*20/100
elif sp>=3000:
	dis=sp*20/100
elif sp<1000:
	dis=0
 	
tamt=sp-dis
print("Discount=",dis)
print("Total Amaount to be paid =",tamt)	
 				

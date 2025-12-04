leap_year=[]
y1=int(input("enter current year"))
y2=int(input("enter a future year"))
while(y1<=y2):
	if(y1%400==0) or (y1%4==0 and y1%100!=0):
		leap_year.append(y1)
	y1+=1
print(leap_year)


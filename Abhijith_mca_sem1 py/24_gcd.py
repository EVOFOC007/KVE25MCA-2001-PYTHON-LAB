a=int(input("enter first number:"))
b=int(input("enter second number:"))
while b!=0:
	temp=b
	b=a%b
	a=temp
print("the GCD is",a)

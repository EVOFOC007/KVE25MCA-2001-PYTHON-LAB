s=input("enter a string:")
if len(s)>1:
	new_s=s[-1]+ s[1:-1]+s[0]
else:
	new_s=s
print("string after swapping 1st and last character;",new_s)

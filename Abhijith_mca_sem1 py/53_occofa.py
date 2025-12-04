list_1=["ANZIL","ABHIJITH","ARUN"]
count=0
for i in list_1:
	for j in i:
		if j=='a' or j=='A':
			count+=1
print("total 'a' found:",count)

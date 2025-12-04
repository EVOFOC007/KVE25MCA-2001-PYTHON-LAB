L1={1,3,4,5}
L2={1,2,3,4}
length1=len(L1)
length2=len(L2)
if length1==length2:
	{
	print"same length"
	}
else
	{
	print"not same length"
	}
li=sum(L1)
lj=sum(L2)
if li==lj:
	{
	print "same sum"
	}
else
	{
	print "not same sum"
	}
i=o,j=0
while i<=len(L1):
	while j<=len(L2):
if L1[i]==L2[j]:
	common = true
	j+=1
	i+=1
if common:
	print("list have common value.")
else:
	print("No common values formed.")	


m_list=[]
n=int(input("enter the limit"))
i=0
while i<n:
	m=int(input("enter a number"))
	if m<=100:
		m_list.append(m)
	else:
		m_list.append("over")
	i+=1
print("list",m_list)


with open("in.txt","r") as f1,open("output.txt","w") as f2:
	for i,line in enumerate(f1,start=1):
		if i % 2 !=0:
			f2.write(line)

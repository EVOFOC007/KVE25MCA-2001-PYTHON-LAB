import csv
with open("data.csv","w",newline="") as f:
	w=csv.writer(f)
	w.writerow(["name","age"])
	w.writerow(["Aju",22])
	w.writerow(["Remya",25])
with open("data.csv","r") as f:
	for row in csv.reader(f):
		print(row)

import csv
with open("dat.csv","w",newline="") as f:
	w=csv.writer(f)
	w.writerow(["name","age","place"])
	w.writerow(["Aju",22,"kochi"])
	w.writerow(["Remya",25,"TVM"])
with open("dat.csv","r") as f:
	for row in csv.reader(f):
		print(row[0],row[2])

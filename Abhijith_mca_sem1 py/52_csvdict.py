import csv
data=[{"name":"Aju","age":22},{"name":"Remya","age":25}]
with open("dict.csv","w",newline="") as f:
	writer=csv.DictWriter(f,fieldnames=["name","age"])
	writer.writeheader()
	writer.writerows(data)
with open("dict.csv","r") as f:
	reader=csv.reader(f)
	for row in reader:
		print(row)

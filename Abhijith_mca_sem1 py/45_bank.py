class Bank:
	def __init__(self,acc_no,name,acc_type,balance):
		self.acc_no=acc_no
		self.name=name
		self.acc_type=acc_type
		self.balance=balance
	def deposit(self,amount):
		self.balance +=amount
	def withdraw(self,amount):
		if amount <= self.balance:
			self.balance -=amount
		else:
			print("Insufficient balance")
b=Bank(123,"Alex","Savings",2000)
b.deposit(500)
b.withdraw(800)
print("Balance:",b.balance)
b.withdraw(1800)


expenses = []

while True:
	name = input("Expense name (Enter to finish): ")
	if name == "":
		break
	amount = float(input("Amount: $"))
	expenses.append((name, amount))

for name, amount in expenses:
	print(f"{name}: ${amount:.2f}")

total = sum(amount for name, amount in expenses)
print(f"Total spent: ${total:.2f}")

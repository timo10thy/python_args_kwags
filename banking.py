accounts = {}
def create_account(account_number, name, **kwargs):
	"""Create an account with optional features like overdraft_limit."""
	name = name.lower() 
	if account_number not in accounts:
		accounts[account_number] = {
			"name": name,
			"balance": 0.0
		}
		accounts[account_number].update(kwargs)
		return f"Account for {name} created successfully."
	else:
		return f"Account number {account_number} already exists!"
def deposit(account_number, amount):
	"""Deposit money into account."""
	if account_number not in accounts:
		return "Account not found!"
	accounts[account_number]["balance"] += amount
	name = accounts[account_number]["name"]
	return f"Deposited {amount} into {name}'s account."
def withdraw(account_number, amount):
	if account_number not in accounts:
		return "Account not found!"
	if accounts[account_number]["balance"] >= amount:
		accounts[account_number]["balance"] -= amount
		name = accounts[account_number]["name"]
		return f"Withdrew {amount} from {name}'s account."
	else:
		return "Insufficient funds."
def transfer(from_acc, to_acc, amount):
	if from_acc not in accounts or to_acc not in accounts:
		return "One or both accounts not found!"
	if accounts[from_acc]["balance"] >= amount:
		accounts[from_acc]["balance"] -= amount
		accounts[to_acc]["balance"] += amount
		return f"Transferred {amount} from {accounts[from_acc]['name']} to {accounts[to_acc]['name']}."
	else:
		return "Insufficient funds."

# Create accounts
print(create_account("1001", "Alice"))
print(create_account("1002", "Bob"))
print(create_account("1003", "alice")) 

# Deposit
print(deposit("1001", 500))
print(deposit("1002", 300))

# Withdraw
print(withdraw("1001", 200))
print(withdraw("1002", 500)) 

# Transfer
print(transfer("1001", "1002", 100))
print(transfer("1002", "1003", 50))

# final state of accounts
print(accounts)


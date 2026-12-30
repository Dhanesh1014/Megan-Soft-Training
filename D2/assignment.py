# Use case: Banking Account Management System


import keyword

# Display Python reserved keywords
print("***** PYTHON KEYWORDS *****")

print(keyword.kwlist)
print("Total Keywords:", len(keyword.kwlist))


# Valid variable names
customer_name = "Dhanesh"
account_number = 100101
account_balance = 25000
deposit_amount = 5000
withdrawal_amount = 2000
is_active = True
_bank_name = "ABC Bank"

# Constants naming convention
MINIMUM_BALANCE = 1000

# Updating account balance
account_balance = account_balance + deposit_amount
account_balance = account_balance - withdrawal_amount

print("\n***** CUSTOMER DETAILS *****")

print("Bank Name:", _bank_name)
print("Customer Name:", customer_name)
print("Account Number:", account_number)
print("Deposit:", deposit_amount)
print("Withdrawal:", withdrawal_amount)
print("Final Balance:", account_balance)
print("Account Active:", is_active)
print("Minimum Balance:", MINIMUM_BALANCE)


# Checking valid variable names

print("\n***** VARIABLE NAME VALIDATION *****")

names = [
    "customer_name",
    "account1",
    "_balance",
    "1account",
    "customer name",
    "account-balance",
    "class",
    "for",
    "AccountBalance"
]

for name in names:

    if name.isidentifier() and not keyword.iskeyword(name):
        print(name, "- Valid variable name")
    else:
        print(name, "- Invalid variable name")
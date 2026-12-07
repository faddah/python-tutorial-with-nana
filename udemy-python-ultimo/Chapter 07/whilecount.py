"""
whilecount.py

Demonstrates count-controlled while loops in Python.
Shows a commented-out example that sums integers 1 through 10,
and an active example that calculates a savings account balance
growing at a 2% annual rate (RATE = 1.02) over 10 years,
printing the balance at the end of each year.
"""

# examples of count-controlled loops
# total = 0
# number = 1
# while number <= 10:
#     total = total + number
#     number = number + 1
#     print(total)
# print("The total is " + str(total))

balance = 50000
RATE = 1.02
year = 1
while year <= 10:
    balance = balance * RATE
    print("Year: " + str(year) + ": " + str(balance))
    year = year + 1

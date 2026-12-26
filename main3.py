#create a function total bill which takes bill amount and tip % as the argument. calculate the total given to the resuranut owner.
def total_bill(given, tip):
    amount = given+((tip/100)*given)
    return amount
total = int(input("How much did you pay?: $"))
tip = int(input("How much percentage tip do you want to pay?: "))
result = total_bill(total,tip)
print(result)
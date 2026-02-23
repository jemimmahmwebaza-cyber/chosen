# Hard-coded price
price = 6700

# Assume customer paid 10000 shillings
paid = 10000

# Calculate change
change = paid - price

# Coin denominations (largest to smallest)
denominations = [1000, 500, 200, 100]

print(f"The price of your item is {price} shillings,")
print(f"and your change is {change} shillings.")
print("Here's the change that uses the fewest coins:\n")

for coin in denominations:
    count = change // coin
    print(f"{coin} shillings: {count}")
    change %= coin
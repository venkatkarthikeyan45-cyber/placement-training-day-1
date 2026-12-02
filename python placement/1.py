price1 = float(input("Enter first product price: "))
price2 = float(input("Enter second product price: "))
total = price1 + price2
higher = max(price1, price2)
lower = min(price1, price2)
print("Total Bill:", total)
print("Higher Price:", higher)
print("Lower Price:", lower)

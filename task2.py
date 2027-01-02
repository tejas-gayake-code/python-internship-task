# Stock Portfolio Tracker

stock_prices = {
    "TCS": 3500,
    "INFY": 1500,
    "RELIANCE": 2800,
    "WIPRO": 500,
    "HDFC": 1700
}

portfolio = {}

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock = input("Enter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    else:
        print("Stock not available!")

print("\nYour Stock Portfolio:")

total_value = 0

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_value += value
    print(stock, "Quantity:", quantity, "Value:", value)

print("\nTotal Portfolio Value:", total_value)
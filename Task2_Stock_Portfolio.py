stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}

portfolio = {}
total = 0

print("STOCK PORTFOLIO TRACKER")

while True:
    stock = input("Enter stock name (or DONE): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\nPORTFOLIO SUMMARY")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total += investment
    print(stock, ":", investment)

print("Total Investment:", total)

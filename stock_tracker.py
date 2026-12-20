# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Get number of stocks
n = int(input("\nHow many different stocks do you want to buy? "))

# User input
for i in range(n):

    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            investment = stock_prices[stock_name] * quantity

            portfolio[stock_name] = quantity
            total_investment += investment

            print("Investment:", "$", investment)

        else:
            print("Quantity must be greater than zero.")

    else:
        print("Stock not available!")

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    print(stock, "| Quantity:", quantity,
          "| Price: $", price,
          "| Total: $", investment)

print("-----------------------------------")
print("Total Investment: $", total_investment)
print("===================================")

# Save portfolio to file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():

        investment = stock_prices[stock] * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | Investment: ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")
# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 180
}

portfolio = {}
total_investment = 0

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

# Get number of different stocks
number_of_stocks = int(input("How many different stocks do you want to add? "))

# Get stock names and quantities
for i in range(number_of_stocks):
    stock = input("Enter stock symbol: ").upper()

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = quantity
    else:
        print("Stock not found in the price list.")

# Calculate total investment
print("\n=== Portfolio Summary ===")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_investment += value

    print(f"{stock}: {quantity} shares × ${price} = ${value}")

print(f"\nTotal Investment: ${total_investment}")

# Optional: Save to a text file
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("=======================\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity
            file.write(f"{stock}: {quantity} shares × ${price} = ${value}\n")

        file.write(f"\nTotal Investment: ${total_investment}")

    print("Portfolio saved to portfolio.txt")
else:
    print("Portfolio was not saved.")

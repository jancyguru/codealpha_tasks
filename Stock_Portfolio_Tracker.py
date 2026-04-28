def stock_portfolio_tracker():
    """
    A simple command-line stock portfolio tracker.
    Users can input stock names and quantities, and the program
    calculates the total investment based on predefined prices.
    """

    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 2800,
        "MSFT": 330
    }

    portfolio = {}
    total_investment = 0

    print(" Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' to finish input.\n")

    # User input loop
    while True:
        stock = input("Enter stock symbol: ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Stock not available. Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    # Calculation
    print("\n Portfolio Summary:")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total_investment += value
        print(f"{stock}: {quantity} shares × ${price} = ${value}")

    print(f"\n Total Investment Value: ${total_investment}")

    # Optional: Save to file
    save = input("\nDo you want to save this to a file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.txt", "w") as file:
            file.write("Stock Portfolio Summary\n")
            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                value = price * quantity
                file.write(f"{stock}: {quantity} × {price} = {value}\n")
            file.write(f"\nTotal Investment: {total_investment}")
        print(" Portfolio saved to portfolio.txt")


if __name__ == "__main__":
    stock_portfolio_tracker()

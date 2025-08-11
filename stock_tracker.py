# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "AMZN": 140,
    "MSFT": 320
}

# Function to get stock input from user
def get_stock_portfolio():
    print("Enter your stock portfolio (e.g., AAPL 10). Type 'done' to finish.")
    portfolio = {}

    while True:
        user_input = input("Stock and quantity: ").strip()
        if user_input.lower() == "done":
            break

        try:
            parts = user_input.split()
            if len(parts) != 2:
                raise ValueError

            stock, quantity = parts
            stock = stock.upper()
            quantity = int(quantity)

            if stock not in stock_prices:
                print(f"⚠️ Stock '{stock}' is not recognized.")
                continue

            if stock in portfolio:
                portfolio[stock] += quantity
            else:
                portfolio[stock] = quantity

        except ValueError:
            print("❌ Invalid input. Format should be: STOCK_NAME QUANTITY (e.g., AAPL 10)")

    return portfolio

# Function to calculate total investment
def calculate_total_investment(portfolio):
    total = 0
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        total += price * qty
    return total

# Function to optionally save to file
def save_to_file(portfolio, total, filename="portfolio_summary.csv"):
    try:
        with open(filename, "w") as file:
            file.write("Stock,Quantity,Price,Total Value\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                file.write(f"{stock},{qty},{price},{price * qty}\n")
            file.write(f"\nTotal Investment,,,{total}\n")
        print(f"📁 Portfolio summary saved to '{filename}'")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

# Main function
def main():
    portfolio = get_stock_portfolio()
    if not portfolio:
        print("⚠️ No valid stock entries found. Exiting.")
        return

    total = calculate_total_investment(portfolio)

    print("\n📊 Portfolio Summary:")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        print(f"  {stock}: {qty} shares @ ${price} = ${price * qty}")

    print(f"\n💰 Total Investment: ${total}")

    choice = input("Do you want to save this to a file? (y/n): ").lower()
    if choice == 'y':
        save_to_file(portfolio, total)

# Run the program
if __name__ == "__main__":
    main()

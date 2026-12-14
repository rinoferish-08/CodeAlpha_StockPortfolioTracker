stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

portfolio = []
total_value = 0

print("Available Stocks:", ", ".join(stock_prices.keys()))

while True:
    ticker = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()
    if ticker == "DONE":
        break
    if ticker not in stock_prices:
        print("Stock not found in price list.")
        continue

    try:
        qty = int(input(f"Enter quantity for {ticker}: "))
        if qty <= 0:
            print("Quantity must be positive.")
            continue
    except ValueError:
        print("Invalid number.")
        continue

    value = stock_prices[ticker] * qty
    total_value += value
    portfolio.append((ticker, qty, stock_prices[ticker], value))

print("\n--- Portfolio Summary ---")
for ticker, qty, price, value in portfolio:
    print(f"{ticker}: {qty} shares @ ${price} = ${value}")
print(f"Total Investment Value: ${total_value}")

save = input("\nSave result to portfolio.csv? (y/n): ").lower().strip()
if save == "y":
    with open("portfolio.csv", "w") as f:
        f.write("Stock,Quantity,Price,Total\n")
        for item in portfolio:
            f.write(f"{item[0]},{item[1]},{item[2]},{item[3]}\n")
        f.write(f"TOTAL,,,{total_value}\n")
    print("Saved to portfolio.csv!")

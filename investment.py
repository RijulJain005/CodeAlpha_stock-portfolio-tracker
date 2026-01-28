import csv
import os

# Hardcoded dictionary of stock prices
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "MSFT": 400,   # Microsoft
    "GOOG": 140    # Google
}

FILE_NAME = "portfolio_test.csv"
def load_investments():
    """Load existing investments from CSV file if it exists."""
    investments = {}
    total_value = 0

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                if row[0] == "Total":
                    total_value = int(row[1])
                else:
                    investments[row[0]] = int(row[1])
    return investments, total_value

def save_investments(investments, total_value):
    """Save investments to CSV file."""
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Value ($)"])  # header row
        for stock, value in investments.items():
            writer.writerow([stock, value])
        writer.writerow(["Total", total_value])
    print(f"Portfolio saved to '{FILE_NAME}'.")

def calculate_investment():
    investments, total_value = load_investments()

    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when finished.\n")

    while True:
        stock = input("Enter stock symbol (e.g., AAPL): ").upper()
        if stock == "DONE":
            break
        elif stock not in stock_prices:
            print("Stock not found in dictionary. Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("Invalid quantity. Please enter a number.")
            continue

        value = stock_prices[stock] * quantity
        investments[stock] = investments.get(stock, 0) + value
        total_value += value

        print(f"Added {quantity} shares of {stock} worth ${value}\n")

    print("\n--- Investment Summary ---")
    for stock, value in investments.items():
        print(f"{stock}: ${value}")
    print(f"Total Investment Value: ${total_value}")

    save_choice = input("\nDo you want to save the updated portfolio? (yes/no): ").lower()
    if save_choice == "yes":
        save_investments(investments, total_value)

# Run the tracker
calculate_investment()
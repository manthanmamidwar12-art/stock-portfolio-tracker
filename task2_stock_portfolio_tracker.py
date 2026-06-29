import json
import os

# Task 2: Stock Portfolio Tracker
# Goal: Build a simple stock tracker that calculates total investment based on manually defined stock prices.

class StockPortfolioTracker:
    """A simple stock portfolio tracker with basic arithmetic and file handling."""
    
    def __init__(self):
        """Initialize the portfolio tracker with hardcoded stock prices."""
        # Hardcoded dictionary of stock prices
        self.stock_prices = {
            "AAPL": 180,
            "TSLA": 250,
            "GOOGL": 140,
            "MSFT": 380,
            "AMZN": 170
        }
        self.portfolio = {}
        self.filename = "portfolio.txt"
    
    def display_available_stocks(self):
        """Display all available stocks and their prices."""
        print("\n" + "=" * 50)
        print("Available Stocks and Prices:")
        print("=" * 50)
        for stock, price in self.stock_prices.items():
            print(f"{stock}: ${price}")
        print("=" * 50 + "\n")
    
    def add_stock(self):
        """Add stocks to the portfolio."""
        self.display_available_stocks()
        
        while True:
            stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()
            
            if stock_name == "DONE":
                break
            
            if stock_name not in self.stock_prices:
                print("Stock not found! Please choose from available stocks.\n")
                continue
            
            try:
                quantity = int(input(f"Enter quantity for {stock_name}: "))
                if quantity <= 0:
                    print("Quantity must be positive!\n")
                    continue
                
                if stock_name in self.portfolio:
                    self.portfolio[stock_name] += quantity
                else:
                    self.portfolio[stock_name] = quantity
                
                print(f"Added {quantity} shares of {stock_name}.\n")
            except ValueError:
                print("Please enter a valid number!\n")
    
    def calculate_total_investment(self):
        """Calculate and display the total investment value."""
        if not self.portfolio:
            print("\nPortfolio is empty! Add some stocks first.\n")
            return 0
        
        print("\n" + "=" * 50)
        print("Portfolio Summary:")
        print("=" * 50)
        
        total_investment = 0
        for stock, quantity in self.portfolio.items():
            price = self.stock_prices[stock]
            investment = price * quantity
            total_investment += investment
            print(f"{stock}: {quantity} shares × ${price} = ${investment}")
        
        print("-" * 50)
        print(f"Total Investment Value: ${total_investment}")
        print("=" * 50 + "\n")
        
        return total_investment
    
    def save_portfolio(self):
        """Save portfolio to a .txt file."""
        if not self.portfolio:
            print("Portfolio is empty! Nothing to save.\n")
            return
        
        try:
            with open(self.filename, 'w') as file:
                file.write("Stock Portfolio Report\n")
                file.write("=" * 50 + "\n\n")
                
                total_investment = 0
                for stock, quantity in self.portfolio.items():
                    price = self.stock_prices[stock]
                    investment = price * quantity
                    total_investment += investment
                    file.write(f"{stock}: {quantity} shares × ${price} = ${investment}\n")
                
                file.write("-" * 50 + "\n")
                file.write(f"Total Investment Value: ${total_investment}\n")
            
            print(f"Portfolio saved to '{self.filename}'\n")
        except IOError as e:
            print(f"Error saving file: {e}\n")
    
    def save_portfolio_csv(self):
        """Save portfolio to a .csv file."""
        if not self.portfolio:
            print("Portfolio is empty! Nothing to save.\n")
            return
        
        csv_filename = "portfolio.csv"
        try:
            with open(csv_filename, 'w') as file:
                file.write("Stock,Quantity,Price,Total Value\n")
                
                total_investment = 0
                for stock, quantity in self.portfolio.items():
                    price = self.stock_prices[stock]
                    investment = price * quantity
                    total_investment += investment
                    file.write(f"{stock},{quantity},{price},{investment}\n")
                
                file.write(f",,Total,{total_investment}\n")
            
            print(f"Portfolio saved to '{csv_filename}'\n")
        except IOError as e:
            print(f"Error saving file: {e}\n")
    
    def run(self):
        """Main menu to run the stock portfolio tracker."""
        print("\n" + "=" * 50)
        print("Stock Portfolio Tracker")
        print("=" * 50 + "\n")
        
        while True:
            print("Options:")
            print("1. Add stocks to portfolio")
            print("2. View portfolio and total investment")
            print("3. Save portfolio to .txt file")
            print("4. Save portfolio to .csv file")
            print("5. Exit")
            
            choice = input("\nSelect an option (1-5): ")
            
            if choice == "1":
                self.add_stock()
            elif choice == "2":
                self.calculate_total_investment()
            elif choice == "3":
                self.save_portfolio()
            elif choice == "4":
                self.save_portfolio_csv()
            elif choice == "5":
                print("Thank you for using Stock Portfolio Tracker!")
                break
            else:
                print("Invalid option! Please select 1-5.\n")

# Run the application
if __name__ == "__main__":
    tracker = StockPortfolioTracker()
    tracker.run()
class ScoopTradingBot:
    def __init__(self, api_key):
        self.api_key = api_key

    def place_order(self, symbol, quantity, order_type):
        print(f"Placing {order_type} order for {quantity} shares of {symbol}.")

if __name__ == "__main__":
    bot = ScoopTradingBot("your_api_key_here")
    bot.place_order("AAPL", 100, "buy") 

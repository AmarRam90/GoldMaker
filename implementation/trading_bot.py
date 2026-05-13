import yfinance as yf
import pandas as pd
import time

class BasicTradingBot:
    def __init__(self, symbol, short_window=20, long_window=50):
        self.symbol = symbol
        self.short_window = short_window
        self.long_window = long_window
        print(f"Initializing Basic Trading Bot for {self.symbol}")

    def fetch_data(self):
        print(f"Fetching market data for {self.symbol}...")
        ticker = yf.Ticker(self.symbol)
        # Fetching last 6 months of data
        data = ticker.history(period="6mo")
        return data

    def calculate_signals(self, data):
        """
        Implements a basic Simple Moving Average (SMA) Crossover strategy.
        - Buy when the Short SMA crosses above the Long SMA
        - Sell when the Short SMA crosses below the Long SMA
        """
        # Calculate SMAs
        data['SMA_Short'] = data['Close'].rolling(window=self.short_window).mean()
        data['SMA_Long'] = data['Close'].rolling(window=self.long_window).mean()

        # Determine signal based on SMA crossover
        data['Signal'] = 0
        # When short moving average is greater than long, it's a bullish trend (Buy)
        data.loc[data['SMA_Short'] > data['SMA_Long'], 'Signal'] = 1
        # When short moving average is less than long, it's a bearish trend (Sell)
        data.loc[data['SMA_Short'] < data['SMA_Long'], 'Signal'] = -1
        
        return data

    def run(self):
        data = self.fetch_data()
        if data.empty:
            print("No data fetched. Exiting.")
            return

        data_with_signals = self.calculate_signals(data)
        latest_data = data_with_signals.iloc[-1]
        
        print("\n--- Latest Market Data & Signal ---")
        print(f"Date: {latest_data.name}")
        print(f"Close Price: ${latest_data['Close']:.2f}")
        print(f"Short SMA ({self.short_window} days): ${latest_data['SMA_Short']:.2f}")
        print(f"Long SMA ({self.long_window} days): ${latest_data['SMA_Long']:.2f}")
        
        signal = latest_data['Signal']
        if signal == 1:
            print(">>> ACTION: BUY (Bullish Trend) <<<")
        elif signal == -1:
            print(">>> ACTION: SELL (Bearish Trend) <<<")
        else:
            print(">>> ACTION: HOLD / NO SIGNAL <<<")

if __name__ == "__main__":
    # You can change the ticker symbol here to test different stocks
    bot = BasicTradingBot(symbol="AAPL", short_window=20, long_window=50)
    bot.run()

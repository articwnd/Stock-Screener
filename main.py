import yfinance as yf
import pandas as pd 
import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox



class StockScreener:
    '''
    Stock screener project - Richard Xiong
    started 9/19/25

    version 0.1.1 10/8/25:
        reformatted all code into class, removed hanging variables 

    '''

    # stock we want to see
    # ticker_symbol = "CMG"

    # Download the default historical data (last year)
    # data = yf.download(ticker_symbol, period = "1y")

    '''
    cd = data["Close"]

    data["SMA20"] = data["Close"].rolling(window=20).mean()
    data["SMA50"] = data["Close"].rolling(window=50).mean()
    '''

    # globals
    Space = None


    # ---------------------
    # __init__
    # ---------------------
    def __init__(self, initial_stock = "MSFT"):
        self.ticker = initial_stock #initial stock ticker variable

        'subplots'
        self.fig, (self.ax1, self.ax2) = plt.subplots(
        2,
        sharex = True,
        )

        self.textbox_ax = plt.axes([0.15, 0.95, 0.2, 0.04])
        self.textbox = TextBox(self.textbox_ax, "Ticker: ", initial = initial_stock)
        self.textbox.on_submit(self.update_ticker)

        self.update_plot()
        


    # calculate RSI using standard RSI formula
    def calculate_RSI(self, series, period=14):
        delta = series.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss.replace(0, float('inf'))
        return 100 - (100 / (1 + rs)) #standard RSI formula

    # update ticker when a new ticker is entered
    def update_ticker(self, text):
        self.ticker = text.upper().strip()
        self.update_plot()

    # update the graphs when a new ticker is entered
    def update_plot(self):
        try:
            data = yf.download(self.ticker, period = "1y")
            if (data.empty):
                self.show_error(f"No data found for ticker: {self.ticker}")
                return

            # calculate indicators
            cd = data["Close"]
            data["SMA20"] = data["Close"].rolling(window=20).mean()
            data["SMA50"] = data["Close"].rolling(window=50).mean()
            data["RSI"] = self.calculate_RSI(cd)

            # clear graphs
            self.ax1.clear()
            self.ax2.clear()

            # top graph
            self.ax1.plot(data.index, cd, label = "Close", color = "black")
            self.ax1.plot(data.index, data["SMA20"], label = "SMA20", color = "blue")
            self.ax1.plot(data.index, data["SMA50"], label = "SMA50", color = "red")
            self.ax1.set_ylabel("Price (USD)")
            self.ax1.legend()
            self.ax1.set_title(f"{self.ticker} Stock Closing Prices")

            # RSI graph
            self.ax2.plot(data.index, data['RSI'], label = "RSI", color = "navy")
            self.ax2.axhline(70, color="red", linestyle="--", alpha=0.5)
            self.ax2.axhline(30, color="green", linestyle="--", alpha=0.5)
            self.ax2.fill_between(data.index, 70, 100, alpha = 0.1, color = "red")
            self.ax2.fill_between(data.index, 0, 30, alpha = 0.1, color = "green")
            self.ax2.set_ylabel("RSI")
            self.ax2.set_xlabel("Date")
            self.ax2.set_ylim(0,100)

            # redraw graph 
            self.fig.canvas.draw_idle()

        except Exception as e:
            self.show_error(f"Error loading {self.ticker}: {str(e)}")

    # clears the graphs and notes an error has occured
    def show_error(self, message):
        self.ax1.clear()
        self.ax2.clear()
        self.ax1.text(0.5, 0.5, message, 
                      ha ="center", 
                      va="center", 
                      transform = self.ax1.transAxes,
                      color = 'red')
        self.ax1.set_title("ERROR")
        self.fig.canvas.draw_idle()

    # show 
    def show(self):
        plt.tight_layout()
        plt.subplots_adjust(top = 0.93)
        plt.show()


screener = StockScreener()
screener.show()


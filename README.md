# rftinternship_day19

Introduction
Stock market data changes continuously over time.
Time-Series Analysis helps in understanding stock price movement, identifying trends, and predicting behavior patterns.
This project analyzes stock prices using Python by calculating moving averages, detecting peaks and drops, and visualizing trends with graphs.

Objective
The main objectives of this project are:
To perform Time-Series Analysis on stock prices
To detect upward and downward trends
To calculate Moving Average
To identify Peaks and Drops in stock prices
To visualize stock performance using graphs
To measure Volatility of stock prices

rolling(window=3).mean()
→ Calculates 3-day moving average.
std()
→ Finds volatility using standard deviation.
plt.plot()
→ Used to draw graph lines.
plt.scatter()
→ Used to highlight peak and drop points.
pd.to_datetime()
→ Converts date into proper date format.

Operations Performed
1. Moving Average
Calculates the rolling average of stock prices to smooth trends.
2. Peak & Drop Detection
Finds:
Highest Stock Price
Lowest Stock Price
3. Volatility Detection
Measures stock price fluctuation using Standard Deviation.
4. Visualization
Displays:
Stock Price Trend
Moving Average Line
Peak & Drop Points

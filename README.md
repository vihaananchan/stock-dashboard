# Stock dashboard

A small Streamlit dashboard for looking at the price history of five large US stocks: Apple, Tesla, Microsoft, Alphabet and Amazon.

Pick a stock and a date range in the sidebar. The page then shows:

- total return, maximum drawdown and current volatility for the chosen range
- the closing price over time
- cumulative return
- 21-day rolling volatility, annualised
- drawdown from the previous peak
- the filtered data as a table

## Data

Each stock has its own CSV file of daily prices (`aapl.csv`, `tsla.csv` and so on) with date, open, high, low, close and volume. The files run up to 17 April 2026. Prices are adjusted for splits, which is why early Apple prices are fractions of a dollar.

## How the numbers are worked out

- **Daily return** is the percentage change in the closing price from one trading day to the next.
- **Cumulative return** compounds the daily returns from the start of the chosen range.
- **Volatility** is the standard deviation of daily returns over the last 21 trading days, scaled by the square root of 252 to give an annual figure.
- **Drawdown** is how far the price sits below its highest close so far in the range. Maximum drawdown is the worst of these.

A range needs at least two trading days. Volatility shows as n/a until there are 21 days of returns.

## Running it

```
pip install streamlit pandas plotly
streamlit run app.py
```

The app finds the CSV files next to `app.py`, so it can be started from any folder.

## Limitations

The data is a fixed download and does not update, so the dashboard only covers the period in the CSV files.

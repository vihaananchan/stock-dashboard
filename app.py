import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

st.title("Stock Market Dashboard")

stocks = ["AAPL", "TSLA", "MSFT", "GOOGL", "AMZN"]

selected_stock = st.sidebar.selectbox("Select Stock", stocks)

file_path = Path(__file__).parent / f"{selected_stock.lower()}.csv"

if not file_path.exists():
    st.error(f"{file_path.name} not found. Make sure you have downloaded and placed it in this folder.")
else:
    df = pd.read_csv(file_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    start_date = st.sidebar.date_input("Start Date", df["Date"].min(), min_value=df["Date"].min(), max_value=df["Date"].max())
    end_date = st.sidebar.date_input("End Date", df["Date"].max(), min_value=df["Date"].min(), max_value=df["Date"].max())

    filtered = df[
        (df["Date"] >= pd.to_datetime(start_date)) &
        (df["Date"] <= pd.to_datetime(end_date))
    ].copy()

    if len(filtered) < 2:
        st.warning("Not enough data for this date range. Check that the start date is before the end date.")
        st.stop()

    filtered["Daily Return"] = filtered["Close"].pct_change()
    filtered["Cumulative Return"] = (1 + filtered["Daily Return"]).cumprod() - 1
    filtered["Volatility"] = filtered["Daily Return"].rolling(window=21).std() * (252 ** 0.5)
    filtered["Peak"] = filtered["Close"].cummax()
    filtered["Drawdown"] = (filtered["Close"] - filtered["Peak"]) / filtered["Peak"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Return", f"{filtered['Cumulative Return'].iloc[-1]*100:.2f}%")
    col2.metric("Max Drawdown", f"{filtered['Drawdown'].min()*100:.2f}%")
    current_vol = filtered["Volatility"].iloc[-1]
    col3.metric("Current Volatility", "n/a" if pd.isna(current_vol) else f"{current_vol*100:.2f}%")

    st.subheader(f"{selected_stock} Price")
    fig1 = px.line(filtered, x="Date", y="Close")
    st.plotly_chart(fig1)

    st.subheader("Cumulative Return")
    fig2 = px.line(filtered, x="Date", y="Cumulative Return")
    st.plotly_chart(fig2)

    st.subheader("Rolling Volatility (Annualised)")
    fig3 = px.line(filtered, x="Date", y="Volatility")
    st.plotly_chart(fig3)

    st.subheader("Drawdown")
    fig4 = px.area(filtered, x="Date", y="Drawdown")
    st.plotly_chart(fig4)

    st.subheader("Raw Data")
    st.dataframe(filtered)
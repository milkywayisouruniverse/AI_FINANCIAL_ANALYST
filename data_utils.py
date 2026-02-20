import yfinance as yf
import ta
import pandas as pd
import plotly.graph_objects as go


def get_stock_summary(ticker):
    """
    Fetch NSE stock data and compute RSI + MACD summary.
    """

    original_ticker = ticker

    if not ticker.endswith(".NS"):
        ticker += ".NS"

    df = yf.download(ticker, period="6mo", interval="1d")

    if df.empty:
        return "No data found for this ticker."

    # Fix multi-index columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    close_series = df["Close"]

    # Compute indicators
    df["rsi"] = ta.momentum.RSIIndicator(close_series).rsi()
    df["macd"] = ta.trend.MACD(close_series).macd()

    latest = df.iloc[-1]

    rsi = round(float(latest["rsi"]), 2)
    macd = round(float(latest["macd"]), 2)
    close = round(float(latest["Close"]), 2)

    macd_signal = "Positive" if macd > 0 else "Negative"

    summary = f"""
Latest Close: {close}
RSI: {rsi}
MACD: {macd_signal}
"""

    return summary


def generate_price_chart(ticker):
    """
    Generate 6-month candlestick chart for NSE stock.
    """

    original_ticker = ticker

    if not ticker.endswith(".NS"):
        ticker += ".NS"

    df = yf.download(ticker, period="6mo", interval="1d")

    if df.empty:
        print("Chart: No data returned")
        return None

    # Fix multi-index columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    required_cols = ["Open", "High", "Low", "Close"]

    for col in required_cols:
        if col not in df.columns:
            print(f"Chart: Missing column {col}")
            return None

    fig = go.Figure(data=[go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        increasing_line_color="green",
        decreasing_line_color="red",
        name="Price"
    )])

    fig.update_layout(
        title=f"{original_ticker} - 6 Month Candlestick Chart",
        template="plotly_dark",
        xaxis_title="Date",
        yaxis_title="Price (₹)",
        height=600,
        xaxis_rangeslider_visible=False
    )

    return fig.to_html(full_html=False, include_plotlyjs="cdn")
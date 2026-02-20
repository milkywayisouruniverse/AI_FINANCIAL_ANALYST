def generate_report(stock_data, sentiment):
    lines = stock_data.strip().split("\n")

    close = lines[0].split(":")[1].strip()
    rsi = float(lines[1].split(":")[1].strip())
    macd_signal = lines[2].split(":")[1].strip()

    if rsi < 30:
        recommendation = "Buy (Oversold opportunity)"
        risk = "Medium"
    elif rsi > 70:
        recommendation = "Hold / Book Profits"
        risk = "Medium-High"
    else:
        recommendation = "Hold"
        risk = "Medium"

    report = f"""
AI Financial Analysis

Latest Close: {close}
RSI: {rsi}
MACD: {macd_signal}

Risk Level: {risk}

Recommendation:
{recommendation}

This evaluation is based on RSI and MACD technical indicators.
"""

    return report
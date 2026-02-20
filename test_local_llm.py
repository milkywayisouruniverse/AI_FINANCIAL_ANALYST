from analyst import generate_report
from data_utils import get_stock_summary

ticker = "TCS"  # Try RELIANCE, INFY, HDFCBANK

stock_data = get_stock_summary(ticker)
sentiment = "Positive"

report = generate_report(stock_data, sentiment)

print("\n===== AI Financial Report =====\n")
print(report)
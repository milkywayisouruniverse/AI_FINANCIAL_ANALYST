from flask import Flask, render_template, request
from analyst import generate_report
from data_utils import get_stock_summary, generate_price_chart

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    ticker = None
    chart = None
    error = None

    if request.method == "POST":
        try:
            ticker = request.form["ticker"].strip().upper()

            stock_data = get_stock_summary(ticker)
            sentiment = "Neutral"

            report = generate_report(stock_data, sentiment)
            chart = generate_price_chart(ticker)

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        report=report,
        ticker=ticker,
        chart=chart,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
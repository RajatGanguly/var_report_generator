import yfinance as yf


def get_price_history(
        symbols,
        period="5y"
):

    prices = yf.download(
        tickers=symbols,
        period=period,
        progress=False,
        auto_adjust=True
    )["Close"]

    return prices
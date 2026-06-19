from utils.portfolio_reader import (
    read_portfolio
)

from utils.nse_data import (
    get_price_history
)

from utils.monte_carlo_var import (
    calculate_portfolio_var
)

from utils.output_writer import (
    save_result
)

from config import (
    HISTORICAL_LOOKBACK
)


def main():

    portfolio = read_portfolio(
        "data/portfolio.xlsx"
    )

    tickers = (
        portfolio[
            "stock_name"
        ]
        .tolist()
    )

    prices = get_price_history(
        tickers,
        HISTORICAL_LOOKBACK
    )

    result = calculate_portfolio_var(
        prices,
        portfolio
    )

    print(result)

    save_result(
        result,
        "output/var_result.csv"
    )


if __name__ == "__main__":
    main()
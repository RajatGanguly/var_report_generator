import numpy as np

from config import (
    CONFIDENCE_LEVEL,
    YEARS,
    TRADING_DAYS,
    SIMULATIONS
)


def calculate_portfolio_var(
        prices,
        portfolio_df
):

    returns = (
        prices
        .pct_change()
        .dropna()
    )

    weights = (
        portfolio_df[
            "total_invested_amount"
        ]
        /
        portfolio_df[
            "total_invested_amount"
        ].sum()
    ).values

    initial_value = (
        portfolio_df[
            "total_invested_amount"
        ].sum()
    )

    mean_returns = (
        returns.mean()
        .values
    )

    covariance = (
        returns.cov()
        .values
    )

    horizon = YEARS * TRADING_DAYS

    random_returns = (
        np.random.multivariate_normal(
            mean_returns,
            covariance,
            (
                horizon,
                SIMULATIONS
            )
        )
    )

    ending_values = []

    for sim in range(
        SIMULATIONS
    ):

        portfolio_return = (
            random_returns[:, sim, :]
            @ weights
        )

        cumulative_growth = (
            np.prod(
                1 + portfolio_return
            )
        )

        ending_values.append(
            initial_value
            * cumulative_growth
        )

    ending_values = np.array(
        ending_values
    )

    percentile_value = np.percentile(
        ending_values,
        (1 - CONFIDENCE_LEVEL)
        * 100
    )

    var = (
        initial_value
        - percentile_value
    )

    losses = (
        initial_value
        - ending_values
    )

    tail_losses = losses[
        losses >= var
    ]

    expected_shortfall = (
        tail_losses.mean()
    )

    return {
        "portfolio_value":
            round(initial_value, 2),

        "VaR_95":
            round(var, 2),

        "Expected_Shortfall_95":
            round(
                expected_shortfall,
                2
            )
    }
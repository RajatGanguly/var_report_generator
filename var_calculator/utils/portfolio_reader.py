import pandas as pd


def read_portfolio(path):

    df = pd.read_excel(
        path,
        sheet_name="portfolio"
    )

    return df
import pandas as pd


def save_result(
        result,
        output_file
):

    pd.DataFrame(
        [result]
    ).to_csv(
        output_file,
        index=False
    )
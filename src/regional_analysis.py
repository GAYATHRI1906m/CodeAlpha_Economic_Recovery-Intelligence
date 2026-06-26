import pandas as pd

def recovery_index(df):

    report = []

    for region in df["Region"].unique():

        region_data = df[
            df["Region"] == region
        ]

        peak = region_data[
            "Unemployment_Rate"
        ].max()

        current = region_data[
            "Unemployment_Rate"
        ].iloc[-1]

        recovery = (
            current / peak
        ) * 100

        report.append([
            region,
            round(peak, 2),
            round(current, 2),
            round(recovery, 2)
        ])

    recovery_df = pd.DataFrame(
        report,
        columns=[
            "Region",
            "Peak",
            "Current",
            "Recovery_Index"
        ]
    )

    return recovery_df
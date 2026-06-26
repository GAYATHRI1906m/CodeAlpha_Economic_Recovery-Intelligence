import pandas as pd

def calculate_covid_impact(df):

    pre_covid = df[
        df["Date"] < "2020-03-01"
    ]

    impact_results = []

    for region in df["Region"].unique():

        region_data = df[
            df["Region"] == region
        ]

        region_pre = pre_covid[
            pre_covid["Region"] == region
        ]

        if len(region_pre) == 0:
            continue

        pre_avg = region_pre[
            "Unemployment_Rate"
        ].mean()

        peak = region_data[
            "Unemployment_Rate"
        ].max()

        impact_score = peak - pre_avg

        impact_results.append([
            region,
            round(pre_avg, 2),
            round(peak, 2),
            round(impact_score, 2)
        ])

    impact_df = pd.DataFrame(
        impact_results,
        columns=[
            "Region",
            "Pre_Covid_Avg",
            "Peak_Unemployment",
            "Impact_Score"
        ]
    )

    return impact_df
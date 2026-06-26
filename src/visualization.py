import matplotlib.pyplot as plt
import seaborn as sns

def unemployment_trend(df):

    plt.figure(figsize=(12,6))

    monthly = df.groupby(
        "Date"
    )["Unemployment_Rate"].mean()

    monthly.plot()

    plt.title(
        "Average Unemployment Trend"
    )

    plt.ylabel("Rate (%)")

    plt.tight_layout()

    plt.savefig(
        "images/unemployment_trend.png"
    )

    plt.close()


def covid_impact_chart(impact_df):

    top10 = impact_df.sort_values(
        "Impact_Score",
        ascending=False
    ).head(10)

    plt.figure(figsize=(10,6))

    sns.barplot(
        data=top10,
        x="Impact_Score",
        y="Region"
    )

    plt.title(
        "Top 10 Most Affected States"
    )

    plt.tight_layout()

    plt.savefig(
        "images/top_affected_states.png"
    )

    plt.close()


def recovery_chart(recovery_df):

    top10 = recovery_df.sort_values(
        "Recovery_Index"
    ).head(10)

    plt.figure(figsize=(10,6))

    sns.barplot(
        data=top10,
        x="Recovery_Index",
        y="Region"
    )

    plt.title(
        "Best Recovery States"
    )

    plt.tight_layout()

    plt.savefig(
        "images/recovery_index.png"
    )

    plt.close()
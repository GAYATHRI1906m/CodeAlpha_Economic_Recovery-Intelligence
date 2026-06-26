def generate_insights(
    impact_df,
    recovery_df
):

    highest_impact = impact_df.sort_values(
        "Impact_Score",
        ascending=False
    ).iloc[0]

    best_recovery = recovery_df.sort_values(
        "Recovery_Index"
    ).iloc[0]

    insights = []

    insights.append(
        f"Most affected state: "
        f"{highest_impact['Region']}"
    )

    insights.append(
        f"COVID Impact Score: "
        f"{highest_impact['Impact_Score']}"
    )

    insights.append(
        f"Best recovery observed in "
        f"{best_recovery['Region']}"
    )

    with open(
        "outputs/insights.txt",
        "w"
    ) as file:

        for line in insights:
            file.write(line + "\n")

    return insights
from src.utils import create_folders

from src.data_cleaning import (
    load_and_clean_data
)

from src.covid_analysis import (
    calculate_covid_impact
)

from src.regional_analysis import (
    recovery_index
)

from src.visualization import (
    unemployment_trend,
    covid_impact_chart,
    recovery_chart
)

from src.insights_generator import (
    generate_insights
)

create_folders()

df = load_and_clean_data(
    "dataset/Unemployment in India.csv"
)

print(
    "\nECONOMIC RECOVERY INTELLIGENCE DASHBOARD\n"
)

impact_df = calculate_covid_impact(df)

recovery_df = recovery_index(df)

impact_df.to_csv(
    "outputs/state_rankings.csv",
    index=False
)

recovery_df.to_csv(
    "outputs/recovery_report.csv",
    index=False
)

unemployment_trend(df)

covid_impact_chart(impact_df)

recovery_chart(recovery_df)

generate_insights(
    impact_df,
    recovery_df
)

print(
    "Analysis Completed Successfully."
)
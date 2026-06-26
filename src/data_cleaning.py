import pandas as pd

def load_and_clean_data(filepath):

    try:
        df = pd.read_csv(filepath)

        # Remove leading/trailing spaces
        df.columns = df.columns.str.strip()

        # Rename columns
        df.rename(columns={
            "Estimated Unemployment Rate (%)":
                "Unemployment_Rate",

            "Estimated Employed":
                "Employed",

            "Estimated Labour Participation Rate (%)":
                "Labour_Participation"
        }, inplace=True)

        # Convert date
        df["Date"] = pd.to_datetime(
            df["Date"],
            dayfirst=True
        )

        # Drop missing values
        df.dropna(inplace=True)

        return df

    except Exception as e:
        print("Error:", e)
        return None
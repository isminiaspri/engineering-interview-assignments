import pandas as pd
import os
import json

def load_data(races_file: str, results_file: str):
    # Load files
    races_df = pd.read_csv(races_file)
    results_df = pd.read_csv(results_file)
    return races_df, results_df

def clean_dfs(races_df: pd.DataFrame, results_df: pd.DataFrame):

    # Create Race datetime column, impute nulls
    races_df['time'] = races_df['time'].fillna("00:00:00")
    results_df['fastestLapTime'] = results_df['fastestLapTime'].fillna("00:00.0")
    races_df['race_datetime'] = races_df['date'] + ' ' + races_df['time']
    races_df['race_datetime'] = pd.to_datetime(races_df['race_datetime'] , utc = True )
    races_df["race_datetime"] = races_df["race_datetime"].dt.strftime("%Y-%m-%dT%H:%M:%S.000")
    # make sure position column is an int and fillna
    results_df['position'] = results_df['position'].fillna(0).astype(int)

    return races_df, results_df

def merge_data(races_df: pd.DataFrame, results_df: pd.DataFrame) -> pd.DataFrame:
    # Inner join to keep only races with matching results
    return pd.merge(races_df, results_df, on="raceId", how="inner")

def create_final_df(df_merged: pd.DataFrame) -> pd.DataFrame:

    # Make sure to get only the winners
    winners_df = df_merged[(df_merged['position'] == 1) & (df_merged['fastestLapTime'] !="00:00.0")]

   # rename of columns 
    final_df = winners_df.rename(columns = {'name': "Race Name",
                             'round': "Race Round",
                             'race_datetime': "Race Datetime",
                             'driverId': "Race Winning driverId",
                             'fastestLapTime': "Race Fastest Lap"})
    
    # prepare the columns for the json file. include year as we can use it for creating the json file
    final_df = final_df[
        [
            "Race Name",
            "Race Round",
            "Race Datetime",
            "Race Winning driverId",
            "Race Fastest Lap",
            "year"
        ]
    ]

    return final_df

def write_json_by_year(df, output_dir="results"):
    # Create folder if not exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Loop over each year
    years = df["year"].unique()

    for year in years:
        # Select rows for this year
        df_year = df[df["year"] == year]

        # Remove the Year column
        df_year = df_year.drop(columns=["year"])

        # Convert to list of dictionaries
        data = df_year.to_dict(orient="records")

        # File path
        output_files = os.path.join(output_dir, f"races_{year}.json")

        # Write JSON
        with open(output_files, "w") as f:
            json.dump(data, f, indent=4)

        print("Created:", output_files)
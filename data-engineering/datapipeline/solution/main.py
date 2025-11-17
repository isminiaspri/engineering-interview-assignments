import pandas as pd
from pipeline import (
    load_data,
    clean_dfs,
    merge_data,
    create_final_df,
    write_json_by_year,
)


def main():
    races, results = load_data(r"C:\Users\Asus\Desktop\interviews\engineering-recruitment-assignments-main\data-engineering\datapipeline\source-data\races.csv", r"C:\Users\Asus\Desktop\interviews\engineering-recruitment-assignments-main\data-engineering\datapipeline\source-data\results.csv")
    
    races_df,results_df = clean_dfs(races, results)

    df = merge_data(races_df,results_df)
    df_final = create_final_df(df)

    write_json_by_year(df_final)


if __name__ == "__main__":
    main()

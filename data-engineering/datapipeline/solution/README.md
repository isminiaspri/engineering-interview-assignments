# Solution README

# Explanatory Data Analysis

In this `EDA.ipynb` file I have analysed both of the data sets `races.csv` and `results.csv` in order to make a final clean merge table in orer to be use in the next stage to create the Json files.
You will see funtions to handle:
- dtypes, null values, renaming and creating columns
- checks for Primary keys, duplicates
# Pipelines

- In the `pipeline.py` you will find simple functions similar to what has been used in the `EDA.ipynb` file that do the following:
1. Read the `races.csv`, `results.csv` files
2. Clean and Transform into Datframes
3. Make a merge for the two tables and create a final table with the columns that are going to be used in the Json file
4. Create json files by grouping by year.

# Main
- Run the `main.py` to execute the `pipeline.py`


## Stretch goals

1. You will find some unit_test in the `unit_test.ipynb` file.
I created two very small sample dataframes and just testest dtypes of columns, check duplicates, null values.

If this data pipeline was in a cloud environment eg GCP

I will still upload the Csv in GCP (depending on sizing)
We will need an orchestration tool eg. Airflow for monitoring and logging 

- if you work withing Azure
you will use a container to store the csv files in.
We need to use pyspark libraries

Analytics - in Azure synapse 
you can also do some aggregation max/sum of races per year

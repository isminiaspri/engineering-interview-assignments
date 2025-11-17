# Solution README

## Explanatory Data Analysis (EDA)

In the `EDA.ipynb` file, I analyzed both datasets (`races.csv` and `results.csv`) to prepare a clean merged table for the next stage: creating the JSON files.

Key steps in EDA include:

- Handling datatypes, null values, renaming, and creating new columns  
- Checking primary keys and detecting duplicates  


## Pipeline

The `pipeline.py` file contains reusable functions similar to the ones used in EDA. The pipeline performs the following:

1. Reads the `races.csv` and `results.csv` files  
2. Cleans and transforms them into DataFrames  
3. Merges the two tables and creates a final table with columns needed for the JSON output  
4. Writes JSON files grouped by year  



## Main

Run `main.py` to execute the pipeline.

##  Strech goals:

## Unit Tests

The `unit_tests.ipynb` file contains unit tests using small sample DataFrames. Tests include:

- Checking datatypes of columns  
- Detecting null values  
- Detecting duplicates  

This ensures that the pipeline functions behave correctly before running on the full dataset.

---

## Cloud Deployment Approach (Stretch Goals)

If this pipeline were deployed in a cloud environment (GCP or Azure), the architecture could include:

1. **Ingestion Layer**  
   - Store raw CSV files in cloud storage (e.g., Google Cloud Storage or Azure Blob Storage)

2. **Processing & Transformation Layer**  
   - Clean, merge, and transform data using Python scripts or dbt  
   - Perform automated tests on the cleaned data  

3. **Orchestration Layer**  
   - Schedule and monitor pipeline execution using Airflow (GCP) or Azure Data Factory  

4. **Analytics Layer**  
   - Load cleaned data into a warehouse (e.g., BigQuery or Azure Synapse)  
   - Aggregate results per year or build dashboards

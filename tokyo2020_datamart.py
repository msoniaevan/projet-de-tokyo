from airflow import DAG
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from datetime import datetime

# Paramètres par défaut
default_args = {
    "start_date": datetime(2024, 1, 1),
    "retries": 1,
}

# Définition du DAG
with DAG(
    dag_id="tokyo2020_datamart",
    default_args=default_args,
    schedule_interval="@hourly",
    catchup=False,
    tags=["bigquery", "datamart", "tokyo2020"],
) as dag:

    # 1️⃣ Dimension Athletes
    dim_athlete = BigQueryInsertJobOperator(
        task_id="build_dim_athlete",
        configuration={
            "query": {
                "query": """
                CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_athlete` AS
                SELECT DISTINCT
                  name AS athlete_name,
                  gender,
                  country,
                  discipline,
                  birth_date,
                  height_m
                FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.athletes`;
                """,
                "useLegacySql": False,
            }
        },
        location="europe-west1",   # 🔥 TRÈS IMPORTANT
    )

    # 2️⃣ Dimension Coach
    dim_coach = BigQueryInsertJobOperator(
        task_id="build_dim_coach",
        configuration={
            "query": {
                "query": """
                CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_coach` AS
                SELECT DISTINCT
                  name AS coach_name,
                  country_code,
                  discipline,
                  event
                FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.coaches`;
                """,
                "useLegacySql": False,
            }
        },
        location="europe-west1",
    )

    # 3️⃣ Dimension Technical Officials
    dim_technical_official = BigQueryInsertJobOperator(
        task_id="build_dim_technical_official",
        configuration={
            "query": {
                "query": """
                CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_technical_official` AS
                SELECT DISTINCT
                  name AS official_name,
                  country,
                  discipline,
                  function
                FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.technicals`;
                """,
                "useLegacySql": False,
            }
        },
        location="europe-west1",
    )

    # 4️⃣ Table de faits Medals
    fact_medals = BigQueryInsertJobOperator(
        task_id="build_fact_medals",
        configuration={
            "query": {
                "query": """
                CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.fact_medals` AS
                SELECT
                  athlete_name,
                  country,
                  discipline,
                  event,
                  medal_type,
                  2020 AS olympic_year
                FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.medals`;
                """,
                "useLegacySql": False,
            }
        },
        location="europe-west1",
    )

    # Dépendances
    [dim_athlete, dim_coach, dim_technical_official] >> fact_medals
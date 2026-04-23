# 1️⃣ Dimension Athletes
CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_athlete`(
	athlete_name STRING NOT NULL PRIMARY KEY NOT ENFORCED,
	gender STRING,
	country STRING,
	discipline STRING,
	birth_date DATE,
	height_m FLOAT64
);

# 2️⃣ Dimension Coach
CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_coach`(
	coach_name STRING NOT NULL PRIMARY KEY NOT ENFORCED,
	country_code STRING,
	discipline STRING,
	event STRING
);

# 3️⃣ Dimension Technical Officials
CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_technical_official`(
	official_name STRING NOT NULL PRIMARY KEY NOT ENFORCED,
	country STRING NOT NULL,
	discipline STRING,
	function STRING 
);

# 4️⃣ Table de faits Medals
CREATE OR REPLACE TABLE `projet-wagon-2.Tokyo_2020_Olympic_Games.fact_medals`(
	athlete_name STRING NOT NULL,
	country STRING,
	discipline STRING,
	event STRING,
	medal_type STRING,
	olympic_year INT64
);

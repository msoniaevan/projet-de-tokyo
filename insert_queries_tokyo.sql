-- 1. Insert dim athletes data-- 1️⃣ Insert dim_athlete data
INSERT INTO `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_athlete` (
  athlete_name,
  gender,
  country,
  discipline,
  birth_date,
  height_m
)
SELECT DISTINCT
  athlete_name,
  gender,
  country,
  discipline,
  birth_date,
  height_m
FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.athletes`;


-- 2️ Insert dim_coach data
INSERT INTO `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_coach` (
  coach_name,
  country_code,
  discipline,
  event
)
SELECT DISTINCT
  coach_name,
  country_code,
  discipline,
  event
FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.coaches`;


-- 3 Insert dim_technical_official data
INSERT INTO `projet-wagon-2.Tokyo_2020_Olympic_Games.dim_technical_official` (
  official_name,
  country,
  discipline,
  role
)
SELECT DISTINCT
  official_name,
  country,
  discipline,
  function AS role
FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.technicals`;


-- 4 Insert fact_medals data
INSERT INTO `projet-wagon-2.Tokyo_2020_Olympic_Games.fact_medals` (
  athlete_name,
  country,
  discipline,
  event,
  medal_type,
  olympic_year
)
SELECT
  athlete_name,
  country,
  discipline,
  event,
  medal_type,
  2020 AS olympic_year
FROM `projet-wagon-2.Tokyo_2020_Olympic_Games.medals`;
``
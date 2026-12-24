
SELECT COUNT(*) AS total_records
FROM air_quality;

SELECT COUNT(DISTINCT city) AS total_cities
FROM air_quality;

SELECT MIN(date) AS start_date, MAX(date) AS end_date
FROM air_quality;

SELECT ROUND(AVG(aqi), 2) AS average_aqi,
       MIN(aqi) AS minimum_aqi,
       MAX(aqi) AS maximum_aqi
FROM air_quality;

SELECT air_quality, COUNT(*) AS total_records
FROM air_quality
GROUP BY air_quality
ORDER BY total_records DESC;

SELECT city, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY average_aqi DESC
LIMIT 10;

SELECT city, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY average_aqi ASC
LIMIT 10;

SELECT year, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY year
ORDER BY year;

SELECT month, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY month
ORDER BY month;

SELECT season, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY season
ORDER BY average_aqi DESC;

SELECT prominent_pollutant, COUNT(*) AS record_count
FROM air_quality
GROUP BY prominent_pollutant
ORDER BY record_count DESC
LIMIT 15;

SELECT city, COUNT(*) AS high_pollution_days
FROM air_quality
WHERE aqi > 300
GROUP BY city
ORDER BY high_pollution_days DESC
LIMIT 15;

SELECT city, ROUND(AVG(aqi), 2) AS average_aqi,
       ROUND(MAX(aqi), 2) AS maximum_aqi,
       ROUND(MIN(aqi), 2) AS minimum_aqi
FROM air_quality
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY average_aqi DESC
LIMIT 15;

SELECT year, season, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY year, season
ORDER BY year, average_aqi DESC;

SELECT city, air_quality, COUNT(*) AS category_count
FROM air_quality
GROUP BY city, air_quality
ORDER BY city, category_count DESC;

SELECT calculated_category, COUNT(*) AS total_records
FROM air_quality
GROUP BY calculated_category
ORDER BY total_records DESC;

SELECT category_match, COUNT(*) AS total_records
FROM air_quality
GROUP BY category_match;

SELECT city, ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
WHERE year = (SELECT MAX(year) FROM air_quality)
GROUP BY city
HAVING COUNT(*) >= 30
ORDER BY average_aqi DESC
LIMIT 10;

SELECT year, COUNT(*) AS total_records,
       ROUND(AVG(aqi), 2) AS average_aqi
FROM air_quality
GROUP BY year
ORDER BY average_aqi DESC;

SELECT city, ROUND(AVG(aqi), 2) AS average_aqi,
       COUNT(*) AS total_days
FROM air_quality
GROUP BY city
HAVING COUNT(*) >= 100
ORDER BY average_aqi DESC;

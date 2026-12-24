# Power BI dashboard guide

Open [Indian_Air_Quality_Dashboard.pbix](Indian_Air_Quality_Dashboard.pbix) in Power BI Desktop. The saved report contains two pages:

- **AQI Overview**: average AQI gauge, year range slicer, top ten cities by average AQI, reported category distribution, and annual AQI trend.
- **Pollutant Breakdown**: top ten exact prominent-pollutant labels by number of city-day records. Combined labels remain separate categories.

The report imports the cleaned CSV. If the project folder moves, update the CSV path in **Data source settings** before refreshing. State and area views are not included because those fields are absent from the dataset.

The `theme.json` and `measures.dax` files provide reusable styling and measures. The saved report uses built-in aggregations.

## Data source and available fields

In Power BI Desktop, select **Get data → Text/CSV** and load `data/cleaned/india_aqi_analysis.csv`. This file contains one row per city and date after the notebook aggregation.

Available fields: `date`, `city`, `no_stations`, `aqi`, `prominent_pollutant`, `air_quality`, `source_records`, `year`, `month`, `month_name`, `season`, `calculated_category`, and `category_match`.

The source has no `state` or `area` fields. The screenshot's state map and Area filter need an independently verified city-to-state lookup before they can be built accurately. Do not guess state values. For now use a city slicer and a city ranking chart. A map can be added if Power BI geocodes the city names correctly, but city names can be ambiguous.

## Suggested one-page layout

Use a dark navy page background and blue/orange accents. Add a title, then arrange visuals like this:

1. Top row: Year and Month slicers.
2. Left top: AQI card or gauge, maximum AQI card, and most frequent pollutant card.
3. Center: AQI by City bar chart (Top N 10 by Average AQI, with record-count filter of at least 30).
4. Right top: AQI trend line by `date`, with `year` and `month_name` slicers.
5. Bottom left: AQI category distribution donut using `air_quality`.
6. Bottom right: pollutant occurrence bar chart. Split `prominent_pollutant` by comma in Power Query if multi-pollutant rows should count once for each pollutant.
7. Add a `city` slicer instead of the unavailable State and Area slicers.

Set `date` to the Date data type, `aqi` to Decimal number, `year` and `month` to Whole number, and `city`, `air_quality`, and `prominent_pollutant` to Text. Sort `month_name` by `month` in Column tools so months appear in calendar order.

## DAX measures

Create these measures from **Modeling → New measure**. The ready-to-copy file is `powerbi/measures.dax`.

```DAX
Average AQI = AVERAGE('india_aqi_analysis'[aqi])
Maximum AQI = MAX('india_aqi_analysis'[aqi])
City-Day Records = COUNTROWS('india_aqi_analysis')
Cities Covered = DISTINCTCOUNT('india_aqi_analysis'[city])
Pollutant Reports = COUNTROWS('india_aqi_analysis')
```

Use `Average AQI` for the main gauge/card and line chart. Put `city` on the bar chart axis and `Average AQI` in Values. Put `air_quality` on the donut Legend and `City-Day Records` in Values. Put `prominent_pollutant` on the pollutant chart axis and `Pollutant Reports` in Values (this counts rows labelled with each exact pollutant text; split combined labels for per-pollutant frequency).

## Refreshing data

If the notebook regenerates the CSV, use **Home → Refresh** in Power BI. Keep the file at the same project-relative path, or update the source path in **Transform data → Data source settings**.

`air_quality` values represent the reported category, while `calculated_category` is derived from AQI thresholds. The notebook also stores `category_match` to make differences inspectable. `prominent_pollutant` is a label, not a measured concentration. This is historical analysis, not a real-time alert dashboard.

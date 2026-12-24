# Indian Air Quality Analysis

An educational project for exploring historical Air Quality Index (AQI) bulletins across Indian cities. It includes the source and cleaned datasets, an analysis notebook, SQL examples, a SQLite database, data profiling reports, and a Streamlit dashboard.

## Project contents

```text
app.py                              Streamlit dashboard
requirements.txt                    Python dependencies
data/raw/India_AQI_Bulletins_Master.csv
                                    Source bulletin data
data/cleaned/india_aqi_analysis.csv City-day analysis dataset
database/indian_air_quality.db      SQLite table: air_quality
notebooks/01_Data_Understanding.ipynb
                                    Data profiling, cleaning, EDA, and export
sql/01_basic_analysis.sql           Example analysis queries
reports/                            Data profiling summaries
```

The original notebook and SQL file were also found under `venv/`; standard copies are in `notebooks/` and `sql/`. The virtual environment itself is local and should not be used as a project source folder.

## Run the dashboard

From the project root, create and activate an environment, install the dependencies, then start Streamlit:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard reads `data/cleaned/india_aqi_analysis.csv`. It provides year and city filters, summary metrics, time trends, category and pollutant charts, city comparisons, a filtered data table, and CSV download.

## Run or refresh the analysis

Open `notebooks/01_Data_Understanding.ipynb` in Jupyter or VS Code and run the cells in order. The notebook reads the raw CSV under `data/raw/`, writes the cleaned city-day dataset under `data/cleaned/`, and replaces the `air_quality` table in the SQLite database.

Install notebook dependencies in the active environment if needed:

```powershell
python -m pip install pandas numpy matplotlib seaborn jupyter ipykernel sqlalchemy
```

Example SQL queries are in `sql/01_basic_analysis.sql`. The database can be opened with any SQLite client.

## Data and interpretation notes

- Dataset source: [Zenodo — India AQI Bulletins](https://zenodo.org/records/11146316). Retain this attribution when sharing the dataset or project.
- Source data contains about 299,974 rows and six columns. The analysis dataset aggregates multiple source rows for each city and date: AQI is averaged, station count uses the maximum, the most common reported category is selected, and pollutant labels are combined.
- `Prominent Pollutant` is categorical; it does not represent pollutant concentration.
- City averages can be affected by coverage and record counts. The dashboard's city ranking requires at least 30 records in the current filter.
- This project analyzes historical data. It is not a real-time monitoring or health alert service.

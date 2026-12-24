from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "cleaned" / "india_aqi_analysis.csv"

st.set_page_config(page_title="Indian Air Quality Dashboard", page_icon="🌫️", layout="wide")
st.title("Indian Air Quality Dashboard")
st.caption("Explore historical city-level AQI records. This is an educational analysis, not a real-time alert service.")

@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    df["aqi"] = pd.to_numeric(df["aqi"], errors="coerce")
    df["city"] = df["city"].fillna("Unknown").astype(str)
    df["air_quality"] = df["air_quality"].fillna("Unknown").astype(str)
    df["prominent_pollutant"] = df["prominent_pollutant"].fillna("Unknown").astype(str)
    df = df.dropna(subset=["date", "aqi"])
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.strftime("%b")
    return df

if not DATA_PATH.exists():
    st.error(f"Analysis data not found at {DATA_PATH.relative_to(ROOT)}. Run the notebook first or restore the cleaned CSV.")
    st.stop()

df = load_data(str(DATA_PATH))
if df.empty:
    st.error("The analysis dataset has no valid date/AQI rows.")
    st.stop()

with st.sidebar:
    st.header("Filters")
    years = sorted(df["year"].dropna().astype(int).unique())
    chosen_years = st.slider("Year range", min_value=int(years[0]), max_value=int(years[-1]), value=(int(years[0]), int(years[-1])))
    city_options = sorted(df["city"].unique())
    chosen_cities = st.multiselect("Cities", city_options, default=[] , help="Leave empty to include every city.")

filtered = df[df["year"].between(*chosen_years)]
if chosen_cities:
    filtered = filtered[filtered["city"].isin(chosen_cities)]
if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()

k1, k2, k3, k4 = st.columns(4)
k1.metric("City-day records", f"{len(filtered):,}")
k2.metric("Average AQI", f"{filtered['aqi'].mean():.1f}")
k3.metric("Cities", f"{filtered['city'].nunique():,}")
k4.metric("Date range", f"{filtered['date'].min():%b %Y} – {filtered['date'].max():%b %Y}")

trend = filtered.groupby("date", as_index=False)["aqi"].mean()
fig_trend = px.line(trend, x="date", y="aqi", title="Average AQI over time", labels={"date": "Date", "aqi": "Average AQI"})
st.plotly_chart(fig_trend, use_container_width=True)

left, right = st.columns(2)
with left:
    categories = filtered["air_quality"].value_counts().rename_axis("Category").reset_index(name="Records")
    st.plotly_chart(px.bar(categories, x="Category", y="Records", title="Reported air quality categories", color="Category"), use_container_width=True)
with right:
    monthly = filtered.groupby("month", as_index=False)["aqi"].mean()
    monthly["Month"] = monthly["month"].map(lambda m: pd.Timestamp(2000, int(m), 1).strftime("%b"))
    st.plotly_chart(px.line(monthly, x="Month", y="aqi", markers=True, title="Average AQI by month", labels={"aqi": "Average AQI"}), use_container_width=True)

left, right = st.columns(2)
city_stats = filtered.groupby("city", as_index=False).agg(average_aqi=("aqi", "mean"), records=("aqi", "count"))
city_stats = city_stats[city_stats["records"] >= 30]
with left:
    st.plotly_chart(px.bar(city_stats.nlargest(10, "average_aqi").sort_values("average_aqi"), x="average_aqi", y="city", orientation="h", title="10 cities with highest average AQI (30+ records)", labels={"average_aqi": "Average AQI", "city": "City"}), use_container_width=True)
with right:
    pollutants = (filtered["prominent_pollutant"].str.split(", ").explode().str.strip().value_counts().head(12).rename_axis("Pollutant").reset_index(name="Records"))
    st.plotly_chart(px.bar(pollutants, x="Records", y="Pollutant", orientation="h", title="Most reported prominent pollutants"), use_container_width=True)

st.subheader("Filtered records")
st.dataframe(filtered.sort_values("date", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False).encode("utf-8"), "india_aqi_filtered.csv", "text/csv")
st.caption("AQI is an index. Prominent Pollutant is a reported category, not a pollutant concentration measurement.")

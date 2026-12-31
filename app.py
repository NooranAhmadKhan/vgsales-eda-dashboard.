import streamlit as st
import pandas as pd
from filters import apply_filters
from charts import (
    plot_sales_by_region,
    plot_yearly_sales_trend,
    plot_top_genres_sales,
    plot_top_platforms,
    plot_top_publishers,
    plot_games_released_per_year,
    plot_na_vs_eu_sales,
    plot_top_games,
    plot_region_genre_heatmap,
    plot_correlation_heatmap,
)

st.set_page_config(page_title="Video Game Sales EDA Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("Data/vgsales.csv")
    df["Publisher"] = df["Publisher"].fillna("Unknown")
    df = df.dropna(subset=["Year"]).copy()
    df["Year"] = df["Year"].astype(int)
    return df

df = load_data()
filtered_df = apply_filters(df)

st.title("Video Game Sales EDA Dashboard")
st.markdown(
    "This dashboard analyzes global video game sales across platforms, genres, regions, and publishers. "
    "Use the sidebar filters to explore the data."
)

st.subheader("Key Performance Indicators")
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Games", f"{len(filtered_df):,}")
k2.metric("Global Sales", f"{filtered_df['Global_Sales'].sum():,.2f}M")
top_genre = filtered_df.groupby("Genre")["Global_Sales"].sum().idxmax() if not filtered_df.empty else "N/A"
k3.metric("Top Genre", top_genre)
top_platform = filtered_df.groupby("Platform")["Global_Sales"].sum().idxmax() if not filtered_df.empty else "N/A"
k4.metric("Top Platform", top_platform)
k5.metric("Avg Sale / Game", f"{filtered_df['Global_Sales'].mean():.2f}M" if not filtered_df.empty else "0.00M")

st.divider()

if filtered_df.empty:
    st.warning("No records match your selected filters. Click Reset / Clear Filters in the sidebar.")
else:
    st.subheader("Sales Trends Over Time")
    st.pyplot(plot_yearly_sales_trend(filtered_df))

    st.subheader("Regions, Genres & Platforms")
    c1, c2 = st.columns(2)
    with c1:
        st.pyplot(plot_sales_by_region(filtered_df))
    with c2:
        st.pyplot(plot_top_genres_sales(filtered_df))

    c3, c4 = st.columns(2)
    with c3:
        st.pyplot(plot_top_platforms(filtered_df))
    with c4:
        st.pyplot(plot_top_publishers(filtered_df))

    st.subheader("Release Volume & Top Games")
    c5, c6 = st.columns(2)
    with c5:
        st.pyplot(plot_games_released_per_year(filtered_df))
    with c6:
        st.pyplot(plot_top_games(filtered_df))

    st.subheader("Regional Comparisons & Correlations")
    c7, c8 = st.columns(2)
    with c7:
        st.pyplot(plot_na_vs_eu_sales(filtered_df))
    with c8:
        st.pyplot(plot_region_genre_heatmap(filtered_df))

    st.pyplot(plot_correlation_heatmap(filtered_df))

    with st.expander("View Filtered Raw Data"):
        st.dataframe(filtered_df, use_container_width=True)

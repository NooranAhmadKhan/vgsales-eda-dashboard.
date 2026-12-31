import streamlit as st

def apply_filters(df):
    st.sidebar.header("Dashboard Filters")

    if st.sidebar.button("Reset / Clear Filters", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    all_genres = ["All"] + sorted(df["Genre"].dropna().unique().tolist())
    selected_genre = st.sidebar.selectbox(
        "Genre",
        options=all_genres,
        index=0,
        key="selected_genre"
    )

    min_year = int(df["Year"].min())
    max_year = int(df["Year"].max())
    year_range = st.sidebar.slider(
        "Release Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        key="year_range"
    )

    all_platforms = sorted(df["Platform"].dropna().unique().tolist())
    selected_platforms = st.sidebar.multiselect(
        "Platform",
        options=all_platforms,
        default=[],
        key="selected_platforms"
    )

    search_text = st.sidebar.text_input(
        "Search Game / Publisher",
        value="",
        placeholder="e.g. Mario, FIFA, Nintendo...",
        key="search_text"
    )

    filtered = df.copy()

    if selected_genre != "All":
        filtered = filtered[filtered["Genre"] == selected_genre]

    filtered = filtered[
        (filtered["Year"] >= year_range[0]) &
        (filtered["Year"] <= year_range[1])
    ]

    if selected_platforms:
        filtered = filtered[filtered["Platform"].isin(selected_platforms)]

    if search_text.strip():
        q = search_text.strip().lower()
        mask = (
            filtered["Name"].str.lower().str.contains(q, na=False) |
            filtered["Publisher"].str.lower().str.contains(q, na=False)
        )
        filtered = filtered[mask]

    return filtered

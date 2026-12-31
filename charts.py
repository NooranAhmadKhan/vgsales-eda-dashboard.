import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_style("whitegrid")

def plot_sales_by_region(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    regions = ["North America", "Europe", "Japan", "Other"]
    values = [
        df["NA_Sales"].sum(),
        df["EU_Sales"].sum(),
        df["JP_Sales"].sum(),
        df["Other_Sales"].sum()
    ]
    colors = ["#2b5b84", "#4a86b8", "#6fa8dc", "#9fc5e8"]
    ax.pie(values, labels=regions, autopct="%1.1f%%", startangle=90, colors=colors)
    ax.set_title("Global Sales Share by Region", fontweight="bold")
    return fig

def plot_yearly_sales_trend(df):
    fig, ax = plt.subplots(figsize=(10, 4))
    yearly = df.groupby("Year")["Global_Sales"].sum()
    ax.fill_between(yearly.index, yearly.values, color="#9fc5e8", alpha=0.5)
    ax.plot(yearly.index, yearly.values, color="#2b5b84", marker="o", linewidth=2)
    ax.set_title("Global Video Game Sales Over Time", fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Global Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_top_genres_sales(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top = df.groupby("Genre")["Global_Sales"].sum().sort_values()
    ax.barh(top.index, top.values, color="#2b5b84")
    ax.set_title("Total Global Sales by Genre", fontweight="bold")
    ax.set_xlabel("Global Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_top_platforms(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top = df.groupby("Platform")["Global_Sales"].sum().sort_values(ascending=False).head(10).sort_values()
    ax.barh(top.index, top.values, color="#4a86b8")
    ax.set_title("Top 10 Platforms by Global Sales", fontweight="bold")
    ax.set_xlabel("Global Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_top_publishers(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    top = df[df["Publisher"] != "Unknown"].groupby("Publisher")["Global_Sales"].sum().sort_values(ascending=False).head(10).sort_values()
    ax.barh(top.index, top.values, color="#2b5b84")
    ax.set_title("Top 10 Publishers by Global Sales", fontweight="bold")
    ax.set_xlabel("Global Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_games_released_per_year(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    counts = df.groupby("Year").size()
    ax.bar(counts.index, counts.values, color="#4a86b8")
    ax.set_title("Number of Games Released per Year", fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Games")
    plt.tight_layout()
    return fig

def plot_na_vs_eu_sales(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.scatterplot(data=df, x="NA_Sales", y="EU_Sales", alpha=0.5, color="#2b5b84", ax=ax)
    ax.set_title("North America vs Europe Sales", fontweight="bold")
    ax.set_xlabel("NA Sales (Millions)")
    ax.set_ylabel("EU Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_top_games(df):
    fig, ax = plt.subplots(figsize=(8, 4))
    top = df.sort_values("Global_Sales", ascending=False).head(10).sort_values("Global_Sales")
    ax.barh(top["Name"], top["Global_Sales"], color="#4a86b8")
    ax.set_title("Top 10 Best-Selling Games", fontweight="bold")
    ax.set_xlabel("Global Sales (Millions)")
    plt.tight_layout()
    return fig

def plot_region_genre_heatmap(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    pivot = df.groupby("Genre")[["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]].sum()
    pivot.columns = ["NA", "EU", "JP", "Other"]
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues", ax=ax)
    ax.set_title("Regional Sales Heatmap by Genre", fontweight="bold")
    plt.tight_layout()
    return fig

def plot_correlation_heatmap(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    corr = df[["Year", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"]].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Sales Correlation Heatmap", fontweight="bold")
    plt.tight_layout()
    return fig

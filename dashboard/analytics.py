import sqlite3
import pandas as pd
import plotly.express as px

DB_PATH = "database/emotions.db"


def get_dashboard_data():

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM mood_logs",
        conn
    )

    conn.close()

    return df


def emotion_pie_chart(df):

    if df.empty:
        return "<h3>No data available</h3>"

    fig = px.pie(
        df,
        names="emotion",
        title="Emotion Distribution"
    )

    return fig.to_html(full_html=False)


def stress_bar_chart(df):

    if df.empty:
        return "<h3>No data available</h3>"

    stress_df = (
        df["stress"]
        .value_counts()
        .reset_index()
    )

    stress_df.columns = [
        "stress",
        "count"
    ]

    fig = px.bar(
        stress_df,
        x="stress",
        y="count",
        title="Stress Level Distribution"
    )

    return fig.to_html(full_html=False)
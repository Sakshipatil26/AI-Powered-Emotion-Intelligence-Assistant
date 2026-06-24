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

    fig = px.pie(
        df,
        names="emotion",
        title="Emotion Distribution"
    )

    return fig.to_html(
        full_html=False
    )


def stress_bar_chart(df):

    fig = px.bar(
        df["stress"].value_counts().reset_index(),
        x="stress",
        y="count",
        title="Stress Level Distribution"
    )

    return fig.to_html(
        full_html=False
    )
import sqlite3

DB_PATH = "database/emotions.db"

def init_db():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mood_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT,
        emotion TEXT,
        confidence REAL,
        stress TEXT,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_emotion(
        text,
        emotion,
        confidence,
        stress
):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO mood_logs(
        text,
        emotion,
        confidence,
        stress
        )
        VALUES(?,?,?,?)
        """,
        (
            text,
            emotion,
            confidence,
            stress
        )
    )

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM mood_logs
    ORDER BY date DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
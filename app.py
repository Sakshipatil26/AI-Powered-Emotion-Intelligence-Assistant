from flask import Flask, render_template, request

from database.db import (
    init_db,
    save_emotion,
    get_history
)

from models.situation_detector import detect_situation

from dashboard.analytics import (
    get_dashboard_data,
    emotion_pie_chart,
    stress_bar_chart
)

from models.emotion_detector import detect_emotion
from models.stress_analyzer import get_stress_level
from models.recommendation_engine import get_recommendation

from utils.voice_assistant import speak

app = Flask(__name__)

# Initialize Database
init_db()


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        text = request.form["text"]

        emotion_data = detect_emotion(text)

        emotion = emotion_data["emotion"]

        stress = get_stress_level(emotion)

        situation = detect_situation(text)

        recommendation_data = get_recommendation(
          text,
          emotion,
          situation,
          stress
        )

        result = {
            "emotion": emotion,
            "confidence": emotion_data["confidence"],
            "stress": stress,
            "situation": situation,
            "insight": recommendation_data["insight"],
            "recommendation": recommendation_data["recommendations"],
            "motivation": recommendation_data["motivation"]
        }

        # Save analysis to database
        save_emotion(
            text,
            emotion,
            emotion_data["confidence"],
            stress
        )

        voice_message = f"""
        hello

        I analyzed your message.

        Your primary emotion appears to be {emotion}.

        Stress level is {stress}.

        {recommendation_data['insight']}

        {recommendation_data['motivation']}
        """

        speak(voice_message)

    return render_template(
        "index.html",
        result=result
    )


@app.route("/history")
def history():

    records = get_history()

    return render_template(
        "history.html",
        records=records
    )


@app.route("/dashboard")
def dashboard():

    df = get_dashboard_data()

    total_records = len(df)

    avg_confidence = round(
        df["confidence"].mean(),
        2
    )

    top_emotion = (
        df["emotion"]
        .value_counts()
        .idxmax()
    )

    pie_chart = emotion_pie_chart(df)

    stress_chart = stress_bar_chart(df)

    return render_template(
        "dashboard.html",

        pie_chart=pie_chart,

        stress_chart=stress_chart,

        total_records=total_records,

        avg_confidence=avg_confidence,

        top_emotion=top_emotion
    )

if __name__ == "__main__":
    app.run(debug=True)
from transformers import pipeline

emotion_model = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def detect_emotion(text):

    result = emotion_model(text)[0]

    emotion = max(result, key=lambda x: x["score"])

    return {
        "emotion": emotion["label"],
        "confidence": round(emotion["score"] * 100, 2)
    }
def get_stress_level(emotion):

    emotion = emotion.lower()

    if emotion in [
        "anger",
        "fear",
        "sadness",
        "disgust"
    ]:
        return "High"

    elif emotion in [
        "surprise"
    ]:
        return "Medium"

    elif emotion in [
        "joy",
        "love"
    ]:
        return "Low"

    return "Medium"
import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")

if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)


def speak(text):

    try:

        engine.say(text)

        engine.runAndWait()

    except Exception as e:

        print("Voice Error:", e)
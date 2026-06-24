def detect_situation(text):

    text = text.lower()

    situations = {

        "academic": [
            "exam","study","assignment",
            "college","university","project"
        ],

        "career": [
            "job","career","interview",
            "placement","resume","internship"
        ],

        "relationship": [
            "friend","family","boyfriend",
            "girlfriend","partner","wife","husband"
        ],

        "health": [
            "doctor","hospital","pain",
            "health","sick","ill"
        ],

        "financial": [
            "money","salary","loan",
            "debt","budget"
        ],

        "travel": [
            "trip","travel","vacation",
            "holiday"
        ]
    }

    for category, words in situations.items():

        if any(word in text for word in words):
            return category

    return "general"
import random

def get_recommendation(text, emotion, situation, stress):

    emotion = emotion.lower()

    recommendation_pool = {

        ("joy", "career"): [
            "Celebrate this professional achievement and reflect on what helped you succeed.",
            "Document your accomplishment and update your portfolio or LinkedIn profile.",
            "Set a new growth goal while the momentum is high."
        ],

        ("joy", "academic"): [
            "Take time to recharge after your hard work.",
            "Reflect on the study methods that worked best for you.",
            "Reward yourself before moving to the next challenge."
        ],

        ("joy", "relationship"): [
            "Enjoy this positive connection and express appreciation.",
            "Strengthen the relationship through meaningful conversations.",
            "Create memorable experiences with the people you value."
        ],

        ("fear", "career"): [
            "Focus on preparation rather than worrying about outcomes.",
            "Break career goals into smaller achievable milestones.",
            "Remember that interviews and setbacks are learning opportunities."
        ],

        ("fear", "academic"): [
            "Focus on one topic at a time instead of everything at once.",
            "Create a realistic study schedule.",
            "Take short breaks to avoid mental fatigue."
        ],

        ("sadness", "relationship"): [
            "Give yourself time to process emotions before making decisions.",
            "Communicate honestly with the people involved.",
            "Seek support from trusted friends or family."
        ],

        ("sadness", "general"): [
            "Allow yourself to acknowledge your feelings without judgment.",
            "Engage in an activity that usually brings you comfort.",
            "Consider talking with someone you trust."
        ],

        ("anger", "general"): [
            "Pause before responding to stressful situations.",
            "Try a short walk or physical activity.",
            "Focus on solutions instead of immediate reactions."
        ],

        ("love", "relationship"): [
            "Express appreciation and gratitude openly.",
            "Spend quality time with the people you care about.",
            "Maintain healthy communication and boundaries."
        ]
    }

    key = (emotion, situation)

    if key in recommendation_pool:

        recommendations = recommendation_pool[key]

    else:

        recommendations = [
            "Take a few minutes to reflect on your current situation.",
            "Focus on one small positive action you can take today.",
            "Prioritize both physical and mental wellbeing."
        ]

    insights = {
        "academic": "The text suggests academic or educational concerns.",
        "career": "The text suggests career or professional development concerns.",
        "relationship": "The text suggests social or relationship-related concerns.",
        "financial": "The text suggests financial concerns.",
        "health": "The text suggests health or wellness concerns.",
        "travel": "The text suggests travel or lifestyle experiences.",
        "general": "General emotional wellbeing analysis."
    }

    motivation_quotes = [
        "Progress is built through consistent small actions.",
        "Every challenge develops new strengths.",
        "You are capable of handling more than you realize.",
        "Growth happens one step at a time.",
        "Today's effort creates tomorrow's opportunities.",
        "Stay patient with your progress."
    ]

    return {
        "insight": insights.get(
            situation,
            "General emotional wellbeing analysis."
        ),
        "recommendations": random.sample(
            recommendations,
            min(3, len(recommendations))
        ),
        "motivation": random.choice(
            motivation_quotes
        )
    }
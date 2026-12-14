"""Interactive gender equality scenarios for Equally."""

import random


# ==========================================
# ORIGINAL EDUCATIONAL SCENARIOS
# ==========================================

SCENARIOS = [
    {
        "id": "SC001",
        "category": "masculinity",
        "title": "Emotions and Masculinity",
        "situation": (
            "A male classmate starts crying after "
            "receiving upsetting news. His friends "
            "tell him to man up. What would you do?"
        ),
        "options": {
            "A": "Tell him to stop crying.",
            "B": "Ignore him because emotions are personal.",
            "C": "Offer support and respect his feelings."
        },
        "correct_answer": "C",
        "explanation": (
            "Expressing emotions is a normal human "
            "experience. Restrictive expectations "
            "about masculinity can discourage "
            "people from seeking support."
        ),
        "reflection": (
            "Why are boys sometimes expected to "
            "hide emotions that everyone experiences?"
        ),
        "knowledge_id": "BIAS004"
    },
    {
        "id": "SC002",
        "category": "leadership",
        "title": "Women in Leadership",
        "situation": (
            "A qualified woman applies to become "
            "a team leader. Someone argues that "
            "men are naturally better leaders. "
            "How should the team decide?"
        ),
        "options": {
            "A": "Evaluate candidates using their qualifications.",
            "B": "Choose a man to avoid disagreement.",
            "C": "Assume women are too emotional to lead."
        },
        "correct_answer": "A",
        "explanation": (
            "Leadership should be evaluated through "
            "competence, experience, and individual "
            "abilities rather than gender stereotypes."
        ),
        "reflection": (
            "Have you encountered assumptions "
            "about leadership based on gender?"
        ),
        "knowledge_id": "SDG002"
    },
    {
        "id": "SC003",
        "category": "inclusion",
        "title": "Equal Employment Opportunities",
        "situation": (
            "A qualified applicant is rejected "
            "solely because of their sexual "
            "orientation. What is the most "
            "inclusive response?"
        ),
        "options": {
            "A": "Accept the decision as normal.",
            "B": "Question the discriminatory basis of the decision.",
            "C": "Ask the applicant to hide their identity."
        },
        "correct_answer": "B",
        "explanation": (
            "Sexual orientation does not determine "
            "professional competence. Employment "
            "decisions should focus on relevant "
            "qualifications and fair treatment."
        ),
        "reflection": (
            "What barriers can prevent qualified "
            "people from receiving equal opportunities?"
        ),
        "knowledge_id": "ID002"
    },
    {
        "id": "SC004",
        "category": "gender_roles",
        "title": "Shared Household Responsibilities",
        "situation": (
            "A father chooses to stay at home "
            "and care for his children while his "
            "partner works. Relatives criticize "
            "him for not being masculine enough."
        ),
        "options": {
            "A": "Support the family's chosen arrangement.",
            "B": "Tell him childcare is only for women.",
            "C": "Insist that he must earn more than his partner."
        },
        "correct_answer": "A",
        "explanation": (
            "Caregiving and earning an income "
            "are not responsibilities exclusive "
            "to a particular gender. Families "
            "can choose arrangements that suit "
            "their needs and circumstances."
        ),
        "reflection": (
            "How can shared responsibilities "
            "benefit families?"
        ),
        "knowledge_id": "SDG002"
    },
    {
        "id": "SC005",
        "category": "prejudice",
        "title": "Generalizing Negative Experiences",
        "situation": (
            "A friend experiences a painful breakup "
            "and begins saying that all men are "
            "terrible people. How would you respond?"
        ),
        "options": {
            "A": "Agree that all men are terrible.",
            "B": "Dismiss your friend's pain completely.",
            "C": "Acknowledge their pain while challenging the generalization."
        },
        "correct_answer": "C",
        "explanation": (
            "Someone's painful experiences deserve "
            "compassion. However, acknowledging "
            "harm does not require blaming an "
            "entire gender for an individual's actions."
        ),
        "reflection": (
            "How can we validate someone's feelings "
            "without encouraging prejudice?"
        ),
        "knowledge_id": "BIAS002"
    },
    {
        "id": "SC006",
        "category": "prejudice",
        "title": "Judging Women by Stereotypes",
        "situation": (
            "A woman disagrees with a male colleague "
            "during a meeting. Another colleague "
            "says that women are always irrational "
            "when challenged."
        ),
        "options": {
            "A": "Assume the stereotype is accurate.",
            "B": "Evaluate her argument rather than her gender.",
            "C": "Exclude women from future discussions."
        },
        "correct_answer": "B",
        "explanation": (
            "Disagreement is not evidence of "
            "irrationality. Arguments should be "
            "evaluated according to their reasoning "
            "rather than gender-based assumptions."
        ),
        "reflection": (
            "Would the same behavior be interpreted "
            "differently if another gender displayed it?"
        ),
        "knowledge_id": "BIAS001"
    },
    {
        "id": "SC007",
        "category": "inclusion",
        "title": "Respecting Personal Identity",
        "situation": (
            "A classmate asks everyone to use "
            "their preferred name. Some students "
            "make jokes about the request."
        ),
        "options": {
            "A": "Join the jokes.",
            "B": "Demand that the classmate explain their private identity.",
            "C": "Use their requested name and treat them respectfully."
        },
        "correct_answer": "C",
        "explanation": (
            "Respectful communication includes "
            "recognizing people's stated names "
            "without pressuring them to disclose "
            "private information."
        ),
        "reflection": (
            "How can everyday language make "
            "people feel included or excluded?"
        ),
        "knowledge_id": "ID005"
    },
    {
        "id": "SC008",
        "category": "harassment",
        "title": "Responding to Harassment",
        "situation": (
            "A classmate reports unwanted sexual "
            "comments. Others dismiss the report "
            "as harmless joking. What should you do?"
        ),
        "options": {
            "A": "Listen respectfully and help them access appropriate support.",
            "B": "Tell them they are overreacting.",
            "C": "Share their experience publicly without permission."
        },
        "correct_answer": "A",
        "explanation": (
            "Reports of harassment deserve careful "
            "and respectful attention. Supporting "
            "the affected person includes respecting "
            "privacy and helping them access "
            "appropriate reporting channels."
        ),
        "reflection": (
            "What makes an environment safer "
            "for people reporting harassment?"
        ),
        "knowledge_id": "LAW002"
    }
]


# ==========================================
# GET AVAILABLE SCENARIO
# ==========================================

def get_scenario(
    category: str = "any",
    previous_id: str = ""
) -> dict:
    """Return an educational scenario without its answer."""

    category = category.strip().casefold()
    previous_id = previous_id.strip().upper()

    available = SCENARIOS

    if category not in ("any", "all", ""):

        available = [
            scenario
            for scenario in SCENARIOS
            if scenario["category"] == category
        ]

    if not available:
        return {
            "status": "category_not_found",
            "available_categories": sorted({
                scenario["category"]
                for scenario in SCENARIOS
            })
        }

    # Avoid repeating the previous scenario
    # when another one is available.

    alternatives = [
        scenario
        for scenario in available
        if scenario["id"] != previous_id
    ]

    scenario = random.choice(
        alternatives or available
    )

    # Do not expose the correct answer yet.

    return {
        "status": "scenario_ready",
        "scenario_id": scenario["id"],
        "category": scenario["category"],
        "title": scenario["title"],
        "situation": scenario["situation"],
        "options": dict(scenario["options"]),
        "instruction": (
            "Present the situation and all three "
            "options. Wait for the user's answer."
        )
    }


# ==========================================
# EVALUATE USER RESPONSE
# ==========================================

def evaluate_response(
    scenario_id: str,
    answer: str
) -> dict:
    """Evaluate a selected scenario answer."""

    scenario_id = scenario_id.strip().upper()
    answer = answer.strip().upper()

    scenario = next(
        (
            item for item in SCENARIOS
            if item["id"] == scenario_id
        ),
        None
    )

    if scenario is None:
        return {
            "status": "scenario_not_found",
            "message": (
                "Please start an available scenario "
                "before submitting an answer."
            )
        }

    if answer not in scenario["options"]:
        return {
            "status": "invalid_answer",
            "message": "Please select A, B, or C."
        }

    correct = (
        answer == scenario["correct_answer"]
    )

    return {
        "status": "evaluated",
        "scenario_id": scenario["id"],
        "title": scenario["title"],
        "selected_answer": answer,
        "selected_option": scenario["options"][answer],
        "is_correct": correct,
        "feedback": (
            "An inclusive response."
            if correct
            else "Consider another perspective."
        ),
        "recommended_answer": scenario["correct_answer"],
        "recommended_option": scenario["options"][
            scenario["correct_answer"]
        ],
        "explanation": scenario["explanation"],
        "reflection": scenario["reflection"],
        "related_knowledge": scenario["knowledge_id"],
        "note": (
            "This activity evaluates a response "
            "to a fictional situation, not the "
            "user's personality or moral character."
        )
    }
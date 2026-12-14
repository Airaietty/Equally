"""Myth versus Fact educational activities for Equally."""

import random


# ==========================================
# EDUCATIONAL STATEMENTS
# ==========================================

MYTH_FACT = [
    {
        "id": "MF001",
        "category": "feminism",
        "statement": (
            "Feminism advocates for women "
            "to become superior to men."
        ),
        "answer": "myth",
        "explanation": (
            "Feminism advocates women's rights "
            "and gender equality rather than "
            "female superiority or hatred of men."
        ),
        "knowledge_id": "EQ003"
    },
    {
        "id": "MF002",
        "category": "masculinity",
        "statement": (
            "Expressing emotions makes a man weak."
        ),
        "answer": "myth",
        "explanation": (
            "Expressing emotions is a normal "
            "human experience. Restrictive gender "
            "expectations can discourage men "
            "from seeking emotional support."
        ),
        "knowledge_id": "BIAS004"
    },
    {
        "id": "MF003",
        "category": "inclusion",
        "statement": (
            "Everyone has a sexual orientation, "
            "gender identity, gender expression, "
            "and sex characteristics."
        ),
        "answer": "fact",
        "explanation": (
            "SOGIESC describes distinct aspects "
            "of human diversity. It applies to "
            "everyone, not exclusively "
            "LGBTQIA+ individuals."
        ),
        "knowledge_id": "ID001"
    },
    {
        "id": "MF004",
        "category": "gender_roles",
        "statement": (
            "Men are naturally less capable "
            "of caring for children."
        ),
        "answer": "myth",
        "explanation": (
            "Caregiving ability should not be "
            "determined solely by gender. Skills, "
            "experience, and individual circumstances "
            "are important considerations."
        ),
        "knowledge_id": "BIAS003"
    },
    {
        "id": "MF005",
        "category": "equality",
        "statement": (
            "Gender equality and equity "
            "are related but distinct concepts."
        ),
        "answer": "fact",
        "explanation": (
            "Equality concerns equal rights and "
            "opportunities. Equity considers "
            "different needs and barriers when "
            "determining appropriate support."
        ),
        "knowledge_id": "EQ002"
    },
    {
        "id": "MF006",
        "category": "prejudice",
        "statement": (
            "Criticizing a man's harmful behavior "
            "automatically constitutes misandry."
        ),
        "answer": "myth",
        "explanation": (
            "Criticism of specific harmful behavior "
            "is different from hostility directed "
            "toward men as an entire group."
        ),
        "knowledge_id": "BIAS002"
    },
    {
        "id": "MF007",
        "category": "prejudice",
        "statement": (
            "Portraying women as inherently "
            "inferior can reinforce misogyny."
        ),
        "answer": "fact",
        "explanation": (
            "Misogyny can involve hostility, "
            "contempt, or beliefs that women "
            "are inherently inferior."
        ),
        "knowledge_id": "BIAS001"
    },
    {
        "id": "MF008",
        "category": "inclusion",
        "statement": (
            "Sexual orientation and gender "
            "identity mean the same thing."
        ),
        "answer": "myth",
        "explanation": (
            "Sexual orientation concerns attraction, "
            "while gender identity concerns a "
            "person's internal understanding "
            "of their gender."
        ),
        "knowledge_id": "ID003"
    },
    {
        "id": "MF009",
        "category": "legal_awareness",
        "statement": (
            "The Philippine Safe Spaces Act "
            "provides protections that are "
            "not limited to women."
        ),
        "answer": "fact",
        "explanation": (
            "Republic Act No. 11313 addresses "
            "specified forms of gender-based "
            "sexual harassment. Its protections "
            "are not limited to women."
        ),
        "knowledge_id": "LAW002"
    },
    {
        "id": "MF010",
        "category": "legal_awareness",
        "statement": (
            "A proposed equality bill automatically "
            "becomes law once it is filed in Congress."
        ),
        "answer": "myth",
        "explanation": (
            "Filing a bill introduces a legislative "
            "proposal. It does not automatically "
            "make the proposal an enacted law. "
            "Current legislative status must be "
            "verified through official records."
        ),
        "knowledge_id": "LAW005"
    },
    {
        "id": "MF011",
        "category": "equality",
        "statement": (
            "Supporting women's rights requires "
            "disregarding men's experiences."
        ),
        "answer": "myth",
        "explanation": (
            "Women's empowerment and recognition "
            "of men's experiences can coexist. "
            "Gender equality does not require "
            "diminishing another group's dignity."
        ),
        "knowledge_id": "EQ001"
    },
    {
        "id": "MF012",
        "category": "sdg5",
        "statement": (
            "SDG 5 includes promoting women's "
            "participation and equal opportunities "
            "for leadership."
        ),
        "answer": "fact",
        "explanation": (
            "SDG Target 5.5 promotes women's "
            "meaningful participation and equal "
            "opportunities for leadership in "
            "political, economic, and public life."
        ),
        "knowledge_id": "SDG002"
    }
]


# ==========================================
# MYTH VS. FACT TOOL
# ==========================================

def get_myth_fact(
    category: str = "any",
    previous_id: str = "",
    item_id: str = "",
    answer: str = ""
) -> dict:
    """
    Retrieve a statement or evaluate an answer.

    Without item_id and answer:
        Return a new educational statement.

    With item_id and answer:
        Evaluate the user's selected answer.
    """

    category = category.strip().casefold()
    previous_id = previous_id.strip().upper()
    item_id = item_id.strip().upper()
    answer = answer.strip().casefold()

    # ======================================
    # EVALUATE AN EXISTING STATEMENT
    # ======================================

    if item_id or answer:

        if not item_id or not answer:
            return {
                "status": "missing_input",
                "message": (
                    "A statement ID and an answer "
                    "are required for evaluation."
                )
            }

        item = next(
            (
                entry for entry in MYTH_FACT
                if entry["id"] == item_id
            ),
            None
        )

        if item is None:
            return {
                "status": "item_not_found",
                "message": (
                    "Please start a Myth vs. Fact "
                    "activity first."
                )
            }

        if answer not in ("myth", "fact"):
            return {
                "status": "invalid_answer",
                "message": "Please select Myth or Fact."
            }

        correct = answer == item["answer"]

        return {
            "status": "evaluated",
            "item_id": item["id"],
            "statement": item["statement"],
            "selected_answer": answer,
            "correct_answer": item["answer"],
            "is_correct": correct,
            "feedback": (
                "That's correct."
                if correct
                else "An opportunity to rethink."
            ),
            "explanation": item["explanation"],
            "related_knowledge": item["knowledge_id"],
            "note": (
                "This activity assesses understanding "
                "of the statement, not the user's "
                "character or personal identity."
            )
        }

    # ======================================
    # RETRIEVE A NEW STATEMENT
    # ======================================

    available = MYTH_FACT

    if category not in ("any", "all", ""):

        available = [
            entry for entry in MYTH_FACT
            if entry["category"] == category
        ]

    if not available:
        return {
            "status": "category_not_found",
            "available_categories": sorted({
                entry["category"]
                for entry in MYTH_FACT
            })
        }

    alternatives = [
        entry for entry in available
        if entry["id"] != previous_id
    ]

    item = random.choice(
        alternatives or available
    )

    # Keep the answer hidden until
    # the user makes a selection.

    return {
        "status": "statement_ready",
        "item_id": item["id"],
        "category": item["category"],
        "statement": item["statement"],
        "options": ["Myth", "Fact"],
        "instruction": (
            "Present the statement and wait "
            "for the user's selection. "
            "Do not reveal the answer yet."
        )
    }
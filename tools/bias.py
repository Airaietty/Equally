"""Educational gender bias assessment for Equally."""

import re


# ==========================================
# GENDER BIAS ASSESSMENT RULES
# ==========================================

BIAS_RULES = [

    {
        "id": "GB001",
        "category": "Misogyny",
        "patterns": [
            r"\bwomen are inferior\b",
            r"\b(all )?women are (stupid|worthless|trash)\b",
            r"\bi hate all women\b",
            r"\bmen are superior to women\b"
        ],
        "explanation": (
            "This language may express hostility "
            "toward women or portray women as "
            "inherently inferior."
        ),
        "alternative": (
            "A person's worth and abilities should "
            "not be determined by gender."
        ),
        "knowledge_id": "BIAS001"
    },

    {
        "id": "GB002",
        "category": "Misandry",
        "patterns": [
            r"\ball men are (trash|evil|worthless|stupid)\b",
            r"\bmen are inferior\b",
            r"\bi hate all men\b",
            r"\bwomen are superior to men\b"
        ],
        "explanation": (
            "This language may generalize hostility "
            "or negative characteristics to men "
            "as an entire group."
        ),
        "alternative": (
            "Criticize specific harmful actions "
            "without blaming an entire gender."
        ),
        "knowledge_id": "BIAS002"
    },

    {
        "id": "GB003",
        "category": "Restrictive Masculinity",
        "patterns": [
            r"\bmen (should|must) (never|not) cry\b",
            r"\bboys (should|must) (never|not) cry\b",
            r"\b(real men|boys|men) (don't|do not) cry\b",
            r"\bcrying makes men weak\b",
            r"\bmen who cry are weak\b"
        ],
        "explanation": (
            "This statement may reinforce expectations "
            "that men must suppress emotions or avoid "
            "showing vulnerability."
        ),
        "alternative": (
            "Expressing emotions and seeking support "
            "are healthy human behaviors regardless "
            "of gender."
        ),
        "knowledge_id": "BIAS004"
    },

    {
        "id": "GB004",
        "category": "Restrictive Gender Roles",
        "patterns": [
            r"\bwomen belong in the kitchen\b",
            r"\bwomen should only stay at home\b",
            r"\bmen should not take care of children\b",
            r"\bmen should never do housework\b",
            r"\bchildcare is only for women\b",
            r"\bhousework is only for women\b"
        ],
        "explanation": (
            "This statement may restrict household, "
            "caregiving, or professional responsibilities "
            "according to gender."
        ),
        "alternative": (
            "Family responsibilities and career choices "
            "should reflect individual abilities, "
            "preferences, and circumstances."
        ),
        "knowledge_id": "BIAS003"
    },

    {
        "id": "GB005",
        "category": "Leadership and Ability Stereotype",
        "patterns": [
            r"\bwomen are too emotional to lead\b",
            r"\bmen are naturally better leaders\b",
            r"\bonly men should lead\b",
            r"\bwomen cannot be leaders\b",
            r"\bgirls are bad at math\b",
            r"\bboys are bad at caregiving\b"
        ],
        "explanation": (
            "This statement may judge competence "
            "through gender stereotypes instead "
            "of individual qualifications."
        ),
        "alternative": (
            "Evaluate leadership and abilities "
            "based on skills, experience, and "
            "individual performance."
        ),
        "knowledge_id": "SDG002"
    },

    {
        "id": "GB006",
        "category": "LGBTQIA+ Discrimination",
        "patterns": [
            r"\bgay people should not be hired\b",
            r"\btransgender people should not be hired\b",
            r"\bgay people should not have rights\b",
            r"\blgbtq(?:ia)? people should not have rights\b",
            r"\bgay people are inferior\b",
            r"\btransgender people are inferior\b"
        ],
        "explanation": (
            "This statement may promote unequal "
            "treatment based on sexual orientation "
            "or gender identity."
        ),
        "alternative": (
            "Everyone deserves dignity and fair "
            "opportunities regardless of sexual "
            "orientation or gender identity."
        ),
        "knowledge_id": "ID005"
    },

    {
        "id": "GB007",
        "category": "Dismissal of Gender-Based Experiences",
        "patterns": [
            r"\bmen cannot be victims\b",
            r"\bmen cannot experience abuse\b",
            r"\bmen cannot experience harassment\b",
            r"\bwomen always lie about abuse\b",
            r"\bwomen always lie about harassment\b"
        ],
        "explanation": (
            "This statement may dismiss someone's "
            "experiences based solely on gender."
        ),
        "alternative": (
            "Reports of harm deserve careful, fair, "
            "and respectful consideration based "
            "on the circumstances."
        ),
        "knowledge_id": "BIAS005"
    }

]


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize(text):
    """Normalize text for pattern matching."""

    text = str(text).casefold()

    text = text.replace("’", "'")
    text = text.replace("‘", "'")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# MAIN ASSESSMENT FUNCTION
# ==========================================

def check_gender_bias(statement: str) -> dict:
    """
    Identify possible gender bias patterns.

    This is an educational screening tool,
    not a definitive judgment of intent.
    """

    statement = statement.strip()

    if not statement:
        return {
            "status": "invalid_input",
            "message": "Please provide a statement."
        }

    normalized = normalize(statement)

    findings = []

    for rule in BIAS_RULES:

        for pattern in rule["patterns"]:

            match = re.search(
                pattern,
                normalized
            )

            if match:

                findings.append({
                    "rule_id": rule["id"],
                    "category": rule["category"],
                    "matched_phrase": match.group(0),
                    "explanation": rule["explanation"],
                    "inclusive_alternative": (
                        rule["alternative"]
                    ),
                    "related_knowledge": (
                        rule["knowledge_id"]
                    )
                })

                break

        if len(findings) >= 3:
            break

    if not findings:

        return {
            "status": "no_pattern_detected",
            "findings": [],
            "message": (
                "No predefined gender bias pattern "
                "was detected. This does not prove "
                "that the statement is unbiased."
            ),
            "limitation": (
                "Context, implicit bias, unfamiliar "
                "wording, and other languages may "
                "require further interpretation."
            )
        }

    return {
        "status": "potential_bias_detected",
        "findings": findings,
        "message": (
            "One or more potentially harmful "
            "language patterns were identified."
        ),
        "context_warning": (
            "Check whether the statement is quoted, "
            "questioned, criticized, negated, or used "
            "sarcastically before interpreting it. "
            "Do not assume the speaker endorses it."
        ),
        "limitation": (
            "Assess the language, not the person's "
            "character, identity, or intentions."
        )
    }
"""Direct educational activity endpoints for Equally."""

from fastapi import APIRouter

from tools.registry import (
    BiasInput,
    ScenarioInput,
    EvaluationInput,
    MythFactInput
)

from tools.bias import check_gender_bias
from tools.scenarios import get_scenario, evaluate_response
from tools.myth_fact import get_myth_fact
from tools.retrieval import load_knowledge


router = APIRouter(
    prefix="/api/activities",
    tags=["Educational Activities"]
)


# ========================================
# KNOWLEDGE REFERENCES
# ========================================

def get_reference(knowledge_id):

    entry = next(
        (
            item for item in load_knowledge()
            if item["id"] == knowledge_id
        ),
        None
    )

    if entry is None:
        return None

    return {
        "title": entry["title"],
        "source": entry["source"],
        "url": entry.get("url")
    }


# ========================================
# GENDER BIAS ASSESSMENT
# ========================================

@router.post("/bias")
def assess_bias(data: BiasInput):

    result = check_gender_bias(data.statement)

    for finding in result.get("findings", []):

        finding["reference"] = get_reference(
            finding.get("related_knowledge")
        )

    return result


# ========================================
# PERSPECTIVE SCENARIOS
# ========================================

@router.post("/scenario")
def start_scenario(data: ScenarioInput):

    return get_scenario(
        category=data.category,
        previous_id=data.previous_id
    )


@router.post("/scenario/answer")
def answer_scenario(data: EvaluationInput):

    result = evaluate_response(
        scenario_id=data.scenario_id,
        answer=data.answer
    )

    if result.get("status") == "evaluated":

        result["reference"] = get_reference(
            result.get("related_knowledge")
        )

    return result


# ========================================
# MYTH VS. FACT
# ========================================

@router.post("/myth-fact")
def myth_fact_activity(data: MythFactInput):

    result = get_myth_fact(
        category=data.category,
        previous_id=data.previous_id,
        item_id=data.item_id,
        answer=data.answer
    )

    if result.get("status") == "evaluated":

        result["reference"] = get_reference(
            result.get("related_knowledge")
        )

    return result
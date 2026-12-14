"""Tool registry for Equally."""

from dataclasses import dataclass
from typing import Callable, Literal

from pydantic import BaseModel, ConfigDict, Field

from tools.retrieval import search
from tools.bias import check_gender_bias
from tools.scenarios import get_scenario, evaluate_response
from tools.myth_fact import get_myth_fact


# ==========================================
# ORIGINAL TOOL STRUCTURE
# ==========================================

@dataclass(frozen=True)
class Tool:
    description: str
    inputs: type[BaseModel]
    run: Callable

    def declaration(self, name):
        return {
            "name": name,
            "description": self.description,
            "parameters": self.inputs.model_json_schema(),
        }


# ==========================================
# INPUT VALIDATION
# ==========================================

class SearchInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    query: str = Field(
        min_length=1,
        max_length=500,
        description="Focused gender equality knowledge query."
    )


class BiasInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    statement: str = Field(
        min_length=1,
        max_length=1500,
        description=(
            "Original statement submitted for "
            "gender bias assessment. Preserve context."
        )
    )


class ScenarioInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    category: Literal[
        "any",
        "masculinity",
        "leadership",
        "inclusion",
        "gender_roles",
        "prejudice",
        "harassment"
    ] = Field(
        default="any",
        description="Requested scenario category."
    )

    previous_id: str = Field(
        default="",
        max_length=20,
        description="Previous scenario ID, if available."
    )


class EvaluationInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    scenario_id: str = Field(
        min_length=1,
        max_length=20,
        description="Exact ID returned by get_scenario."
    )

    answer: str = Field(
        min_length=1,
        max_length=10,
        description="User's selected answer: A, B, or C."
    )


class MythFactInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    category: Literal[
        "any",
        "feminism",
        "masculinity",
        "inclusion",
        "gender_roles",
        "equality",
        "prejudice",
        "legal_awareness",
        "sdg5"
    ] = Field(
        default="any",
        description="Requested Myth vs. Fact category."
    )

    previous_id: str = Field(
        default="",
        max_length=20,
        description="Previously completed statement ID."
    )

    item_id: str = Field(
        default="",
        max_length=20,
        description=(
            "Exact active statement ID. "
            "Leave empty when requesting a new statement."
        )
    )

    answer: str = Field(
        default="",
        description=(
            "User's selected answer. Leave empty "
            "when requesting a new statement."
        )
    )


# ==========================================
# AVAILABLE TOOLS
# ==========================================

TOOLS: dict[str, Tool] = {

    "search_knowledge": Tool(
        description=(
            "Search Equally's curated knowledge base "
            "for information about gender equality, "
            "feminism, stereotypes, misogyny, "
            "misandry, LGBTQIA+ inclusion, SOGIESC, "
            "Philippine laws, and SDG 5. "
            "Returns passages, source names, URLs, "
            "and legal classifications. "
            "Use before answering educational "
            "questions about these topics. "
            "Does not provide live legislative updates."
        ),
        inputs=SearchInput,
        run=search
    ),

    "check_gender_bias": Tool(
        description=(
            "Examine statements for predefined patterns "
            "of potential gender bias, misogyny, "
            "misandry, restrictive gender roles, "
            "and LGBTQIA+ discrimination. "
            "Report actual categories and explanations. "
            "Consider context and quotations. "
            "Never judge the user's character. "
            "No detected pattern does not prove "
            "that a statement is unbiased."
        ),
        inputs=BiasInput,
        run=check_gender_bias
    ),

    "get_scenario": Tool(
        description=(
            "Start an interactive gender equality "
            "perspective-taking scenario. "
            "Returns a scenario ID, situation, "
            "and three multiple-choice options. "
            "Do not reveal the answer. "
            "Wait for the user to select A, B, or C."
        ),
        inputs=ScenarioInput,
        run=get_scenario
    ),

    "evaluate_response": Tool(
        description=(
            "Evaluate the user's selected answer "
            "to an active educational scenario. "
            "Use the exact scenario ID returned "
            "by get_scenario. "
            "Returns feedback, recommended response, "
            "explanation, and reflection question. "
            "Do not invent IDs or answers. "
            "Never judge the user's personality."
        ),
        inputs=EvaluationInput,
        run=evaluate_response
    ),

    "get_myth_fact": Tool(
        description=(
            "Start or evaluate a Myth versus Fact "
            "educational activity. "
            "To start, provide a category and optionally "
            "the previous statement ID. "
            "Leave item_id and answer empty. "
            "Present the returned statement without "
            "revealing its answer. "
            "After the user selects Myth or Fact, "
            "call this tool with the exact item_id "
            "and selected answer. "
            "Use the returned feedback and explanation. "
            "Never invent statement IDs or results."
        ),
        inputs=MythFactInput,
        run=get_myth_fact
    ),

}

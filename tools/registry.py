"""Tool registry for Equally."""

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ConfigDict, Field

from tools.retrieval import search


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
# KNOWLEDGE SEARCH INPUT VALIDATION
# ==========================================

class SearchInput(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    query: str = Field(
        min_length=1,
        max_length=500,
        description=(
            "A focused search query about gender "
            "equality, feminism, gender stereotypes, "
            "misogyny, misandry, LGBTQIA+ inclusion, "
            "SOGIESC, Philippine laws, proposed "
            "equality legislation, or SDG 5."
        )
    )


# ==========================================
# AVAILABLE TOOLS
# ==========================================

TOOLS: dict[str, Tool] = {

    "search_knowledge": Tool(

        description=(
            "Search Equally's curated educational "
            "knowledge base for relevant information "
            "about gender equality, feminism, "
            "gender bias, LGBTQIA+ inclusion, "
            "SOGIESC, Philippine gender-related "
            "laws, and Sustainable Development "
            "Goal 5. "
            "Returns relevant passages, source names, "
            "reference URLs, and legal classifications "
            "when available. "
            "Use before answering questions about "
            "these topics. "
            "An empty result means no useful match "
            "was found. "
            "This tool does not provide live legal "
            "or legislative updates."
        ),

        inputs=SearchInput,

        run=search

    ),

}
"""Knowledge retrieval for Equally."""

import json
import re
from pathlib import Path


# ==========================================
# KNOWLEDGE BASE CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

KNOWLEDGE_FILE = ROOT / "knowledge" / "equality.json"

MAX_RESULTS = 3
MIN_SCORE = 4
MAX_RESULT_LENGTH = 3800


# ==========================================
# COMMON WORDS
# ==========================================

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was",
    "were", "be", "been", "being", "of",
    "to", "in", "on", "at", "for", "with",
    "from", "by", "and", "or", "but", "as",
    "it", "its", "this", "that", "these",
    "those", "i", "me", "my", "you", "your",
    "we", "our", "they", "their", "what",
    "which", "who", "where", "when", "why",
    "how", "can", "could", "would", "should",
    "do", "does", "did", "have", "has",
    "tell", "explain", "please", "about",
    "some", "any", "more", "know",
    "mean", "means", "meaning", "understand",
    "give", "help", "learn"
}


# ==========================================
# LOAD KNOWLEDGE BASE
# ==========================================

def load_knowledge():
    """Read the local educational dataset."""

    with KNOWLEDGE_FILE.open(
        "r",
        encoding="utf-8-sig"
    ) as file:
        return json.load(file)


# ==========================================
# TEXT PREPROCESSING
# ==========================================

def normalize(text):
    """Convert text into searchable lowercase words."""

    return " ".join(
        re.findall(
            r"\w+",
            str(text).casefold()
        )
    )


def tokenize(text):
    """Remove common words from searchable text."""

    return {
        word
        for word in normalize(text).split()
        if word not in STOP_WORDS
    }


def contains_phrase(text, phrase):
    """Check for complete words or phrases."""

    if not phrase:
        return False

    return f" {phrase} " in f" {text} "


# ==========================================
# RELEVANCE SCORING
# ==========================================

def calculate_score(query, entry):
    """Calculate the relevance of a knowledge entry."""

    query_text = normalize(query)
    query_words = tokenize(query)

    if not query_words:
        return 0

    title = normalize(
        entry.get("title", "")
    )

    title_words = tokenize(title)

    keywords = entry.get("keywords", [])

    keyword_words = tokenize(
        " ".join(keywords)
    )

    content_words = tokenize(
        entry.get("content", "")
    )

    score = 0

    # Give priority to title matches.

    score += len(
        query_words & title_words
    ) * 5

    # Match important topic keywords.

    score += len(
        query_words & keyword_words
    ) * 3

    # Include matching words in the content.

    score += len(
        query_words & content_words
    )

    # Bonus for a complete title match.

    if contains_phrase(query_text, title):
        score += 10

    # Bonus for complete keyword matches.

    for keyword in keywords:
        phrase = normalize(keyword)

        if contains_phrase(query_text, phrase):
            score += 4

    return score


# ==========================================
# PREPARE RETRIEVED PASSAGES
# ==========================================

def prepare_result(entry, score):
    """Preserve content and reference information."""

    result = {
        "id": entry["id"],
        "category": entry["category"],
        "title": entry["title"],
        "content": entry["content"],
        "data_type": entry.get(
            "data_type",
            "factual"
        ),
        "source": entry["source"],
        "url": entry.get("url"),
        "relevance_score": score
    }

    # Preserve the distinction between enacted
    # laws and proposed legislation.

    if "legal_status" in entry:
        result["legal_status"] = entry["legal_status"]

    if entry.get("legal_status") == "legislative_proposal":
        result["verification_note"] = (
            "This is a stored legislative record. "
            "Current legislative status requires "
            "verification from official sources."
        )

    return result


# ==========================================
# MAIN SEARCH FUNCTION
# ==========================================

def search(query: str) -> list:
    """
    Search Equally's knowledge base.

    Return up to three relevant passages
    with source information.

    Return an empty list when no useful
    match is found.
    """

    if not query or not query.strip():
        return []

    knowledge = load_knowledge()

    matches = []

    for entry in knowledge:

        score = calculate_score(
            query,
            entry
        )

        if score >= MIN_SCORE:

            matches.append(
                prepare_result(entry, score)
            )

    # Sort the most relevant documents first.

    matches.sort(
        key=lambda item: item["relevance_score"],
        reverse=True
    )

    results = []

    # Keep results within the starter
    # workflow's tool output limit.

    for match in matches[:MAX_RESULTS]:

        candidate = results + [match]

        serialized = json.dumps(
            candidate,
            ensure_ascii=False
        )

        if len(serialized) <= MAX_RESULT_LENGTH:
            results.append(match)

    return results
import re

# Common words that do not help identify relevant documents.
STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "do",
    "does",
    "for",
    "how",
    "i",
    "in",
    "is",
    "it",
    "of",
    "on",
    "the",
    "to",
    "what",
    "when",
    "where",
    "which",
    "who",
    "why",
    "with",
}


def tokenize(text: str) -> set[str]:
    """
    Convert text into a set of lowercase keywords.
    """

    words = re.findall(r"[a-z0-9_]+", text.lower())

    return {word for word in words if word not in STOP_WORDS}


def retrieve_documents(
    query: str,
    chunks: list[dict],
    top_k: int = 3,
) -> list[dict]:
    """
    Retrieve the most relevant document chunks using keyword matching.
    """

    query_keywords = tokenize(query)

    if not query_keywords or top_k <= 0:
        return []

    results = []

    for chunk in chunks:
        # Include the section name as well as the actual content.
        searchable_text = chunk["section"] + " " + chunk["content"]

        chunk_keywords = tokenize(searchable_text)

        # Count how many distinct query keywords appear in the chunk.
        matching_keywords = query_keywords.intersection(chunk_keywords)

        score = len(matching_keywords)

        # Ignore chunks with no matching keywords.
        if score > 0:
            result = chunk.copy()

            result["score"] = score
            result["matching_keywords"] = sorted(matching_keywords)

            results.append(result)

    # Sort from highest to lowest relevance.
    results.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    return results[:top_k]

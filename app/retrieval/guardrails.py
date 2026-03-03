MIN_SCORE_THRESHOLD = 0.50
MIN_REQUIRED_CHUNKS = 1


def validate_retrieval(results):
    """
    Guardrail validation before LLM is called.
    """

    if not results:
        return False, "No relevant document content found."

    # Filter by similarity score
    high_confidence = [r for r in results if r.score >= MIN_SCORE_THRESHOLD]

    if len(high_confidence) < MIN_REQUIRED_CHUNKS:
        return False, "Low confidence retrieval. Cannot answer safely."

    return True, high_confidence
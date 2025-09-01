from utils.ollama_client import call_ollama

def generate_answer(
        question: str,
        context_passages: list,
        model: str = "qwen2.5:latest"  # ← par défaut Qwen 2.5
    ) -> str:
    """
    Generate an answer using the validated context passages.
    The answer will be in the same language as the question (English or French).

    Args:
        question (str): The user's question.
        context_passages (list): Passages validated by the Critiqueur.
        model (str): LLM to call via Ollama (default: "qwen2.5:latest").

    Returns:
        str: The generated answer, stripped of leading/trailing spaces.
    """
    # Rebuild context text (handles keys "texte" or "text")
    context = "\n\n".join(
        [p.get("texte") or p.get("text", "") for p in context_passages]
    )

    prompt = f"""
You are a bilingual psychology assistant. Using ONLY the context below, answer the question accurately.
- If the QUESTION is in English, answer in English.
- If the QUESTION is in French, answer in French.
- If the information is not in the context, politely say you don't have enough information.

### CONTEXT:
{context}

### QUESTION:
{question}

### ANSWER:
"""

    answer = call_ollama(prompt, model=model)
    return answer.strip()

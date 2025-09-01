from crag.crag_utils import call_crag, parse_crag_response

def critique_response(texte: str, model="mistral") -> str:
    with open("crag/crag_prompt.txt", "r", encoding="utf-8") as f:
        prompt_template = f.read()

    prompt = prompt_template.replace("{query}", texte).replace("{document}", texte)
    result = call_crag(prompt, model=model)
    score, verdict = parse_crag_response(result)

    return f"Score: {score}\n\nCritique:\n{verdict}"

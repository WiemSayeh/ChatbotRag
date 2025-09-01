import json
from utils.ollama_client import call_ollama

def critique_sources(question: str, contexts: list[str], model: str = "mistral"):
    with open("critiqueur/critique_prompt.txt", "r", encoding="utf-8") as f:
        prompt_template = f.read()

    full_context = "\n\n".join([f"- {c}" for c in contexts])
    prompt = prompt_template.replace("{question}", question).replace("{contexts}", full_context)

    raw_result = call_ollama(prompt, model=model)

    try:
        critiques = json.loads(raw_result)  # Tenter de parser la réponse JSON
    except json.JSONDecodeError:
        # En cas d’erreur, retourner le texte brut sous forme d’une liste avec un dict minimal
        critiques = [{
            "text": raw_result,
            "source": "inconnue",
            "score": 0,
            "comment": "Sortie brute non formatée"
        }]
    return critiques

from utils.ollama_client import call_ollama

def call_crag(prompt: str, model: str = "mistral") -> str:
    return call_ollama(prompt, model=model).strip()

def parse_crag_response(response: str):
    import re

    # Extraire un score entre 0 et 1 (ex: "Score: 0.82")
    score_match = re.search(r"score[:\s]+([0-1](?:\.\d+)?)", response, re.IGNORECASE)
    score = float(score_match.group(1)) if score_match else 0.0
    return score, response.strip()

from utils.ollama_client import call_ollama

def improve_query(query: str, model: str = "llama3") -> str:
    """
    Améliore une requête utilisateur avec une boucle Self-RAG :
    - Reformulation initiale
    - Auto-critique (validation ou correction)
    - Retourne la requête finale validée
    """

    # 1. Reformulation initiale
    with open("query_improver/reformulation_prompt.txt", "r", encoding="utf-8") as f:
        reformulation_template = f.read()

    reformulation_prompt = reformulation_template.replace("{query}", query)
    candidate_query = call_ollama(reformulation_prompt, model=model).strip()

    # 2. Auto-critique de la reformulation (Self-RAG step)
    critique_prompt = f"""
    Tu es un assistant expert.
    Requête initiale : "{query}"
    Reformulation proposée : "{candidate_query}"

    Vérifie si la reformulation est :
    - Fidèle à la question initiale
    - Plus claire et complète
    - Directement utilisable pour la recherche d'information

    Si tout est correct, réponds uniquement par : VALIDÉE
    Sinon, propose une meilleure reformulation (donne uniquement la requête reformulée).
    """

    critique = call_ollama(critique_prompt, model=model).strip()

    # 3. Validation ou correction
    if "VALIDÉE" in critique.upper():
        return candidate_query
    else:
        # Le modèle propose une nouvelle reformulation corrigée
        return critique

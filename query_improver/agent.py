from utils.ollama_client import call_ollama

def improve_query(query: str, model: str = "llama3") -> str:
    with open("query_improver/reformulation_prompt.txt", "r", encoding="utf-8") as f:
        prompt_template = f.read()

    prompt = prompt_template.replace("{query}", query)
    improved_query = call_ollama(prompt, model=model)
    return improved_query.strip()

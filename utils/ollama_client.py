import requests

def call_ollama(prompt, model="llama3", stream=False):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": stream
        }
    )
    if response.status_code == 200:
        return response.json()["response"]
    else:
        raise Exception(f"Ollama Error: {response.text}")

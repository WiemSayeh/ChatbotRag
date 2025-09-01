# pipeline/validate_sources.py

from agent.critic_agent import CriticAgent
import json

# Exemple : documents récupérés par le retriever
retrieved_docs = [
    {"content": "Le stress chronique peut affaiblir le système immunitaire."},
    {"content": "Les aliens sont responsables de l'anxiété humaine."}
]

query = "Quels sont les effets du stress chronique sur la santé ?"

agent = CriticAgent(model="crag", threshold=0.6)
validated = agent.evaluate_documents(query, retrieved_docs)

# Sauvegarder les documents validés
with open("data/validated_docs.json", "w", encoding="utf-8") as f:
    json.dump(validated, f, indent=2, ensure_ascii=False)

print(f"{len(validated)} documents validés.")

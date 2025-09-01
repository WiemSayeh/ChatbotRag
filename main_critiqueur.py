import sys
import os

# Ajoute la racine au path pour les imports
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from agent.critic_agent import critique_response

reponse_exemple = """
La thérapie cognitivo-comportementale (TCC) est efficace pour traiter l’anxiété. Elle aide à identifier les pensées irrationnelles et à les remplacer par des pensées plus réalistes. Elle est utilisée depuis les années 1950, notamment par Freud. Les études montrent un taux de succès élevé.
"""

critique = critique_response(reponse_exemple, model="mistral")  # ou "llama3", si tu préfères

print("📝 Critique générée par l'agent CRAG :\n")
print(critique)

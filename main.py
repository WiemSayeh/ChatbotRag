from utils.ollama_client import call_ollama
from query_improver.agent import improve_query
from pdf_search.search import PDFSearcher
from critiqueur.critiqueur_agent import critique_sources
from generator.response_generator import generate_answer
import json

PDF_FOLDER = r"C:\Users\gg\Desktop\stage 2\chatbot-rag\pdf_search\data\stress_anxiety_pdfs"

def main():
    searcher = PDFSearcher(PDF_FOLDER)

    print("==== Agentic RAG Chatbot Demo ====\n")
    print("Phases: Query Improver → Retriever → Critiqueur → Generator\n")

    while True:
        question = input("Enter your question (or type 'exit' to quit): ")
        if question.lower() == 'exit':
            break

        # Étape 1 : Query Improver
        print("\n[1] Reformulating the question...")
        improved_question = improve_query(question, model="llama3")
        print(f"→ Reformulated question: {improved_question}")

        # Étape 2 : Retrieval from PDFs
        print("\n[2] Searching in documents (PDF)...")
        results = searcher.query(improved_question, top_k=5)
        raw_contexts = [r['text'] for r in results]

        if not raw_contexts:
            print("No documents found.")
            continue

        # Étape 3 : Critiqueur (Validation)
        print("\n[3] Filtering and validating passages...")
        critique_output = critique_sources(improved_question, raw_contexts, model="mistral")

        if isinstance(critique_output, list):
            critiques = critique_output
        else:
            try:
                critiques = json.loads(critique_output)
            except json.JSONDecodeError:
                print("Error: Critiqueur output is not valid JSON:\n")
                print(critique_output)
                continue

        if not critiques:
            print("No valid passages after critique.")
            continue

        print("\n→ Validated Passages:")
        for i, passage in enumerate(critiques, 1):
            print(f"\nPassage {i}:")
            print(f"- Source: {passage.get('source', 'Unknown')}")
            print(f"- Score : {passage.get('score', 'N/A')}")
            print(f"- Text  : {passage.get('text', '...')[:300]}...")  # tronqué pour clarté

        # Étape 4 : Génération de réponse
        print("\n[4] Generating answer...")
        response = generate_answer(improved_question, critiques, model="mistral")

        print("\n→ Final Answer:")
        print(response)
        print("\n----------------------------------------\n")

if __name__ == "__main__":
    main()

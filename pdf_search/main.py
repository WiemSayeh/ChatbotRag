from search import PDFSearcher

PDF_FOLDER = r"C:\Users\gg\Desktop\stage 2\chatbot-rag\pdf_search\data\stress_anxiety_pdfs"

def main():
    searcher = PDFSearcher(PDF_FOLDER)
    while True:
        question = input("\nPose ta question (ou 'exit' pour quitter) : ")
        if question.lower() == 'exit':
            break
        results = searcher.query(question, top_k=5)
        print("\n--- Résultats ---")
        for i, r in enumerate(results, 1):
            print(f"\n[{i}] (Fichier: {r['source_file']})")
            print(r['text'][:1000])  # afficher 1000 caractères max du paragraphe

if __name__ == "__main__":
    main()

import fitz  # PyMuPDF
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    return full_text

def extract_texts_from_folder(folder_path: str) -> dict:
    """
    Retourne un dict {nom_fichier: texte_complet}
    """
    texts = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".pdf"):
            full_path = os.path.join(folder_path, filename)
            texts[filename] = extract_text_from_pdf(full_path)
    return texts

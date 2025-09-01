from .embedder import Embedder
from .indexer import Indexer
from .splitter import split_text_into_paragraphs
from .extract import extract_texts_from_folder
import numpy as np

class PDFSearcher:
    def __init__(self, pdf_folder: str):
        print(" Extraction des textes...")
        self.texts_by_file = extract_texts_from_folder(pdf_folder)
        
        print(" Découpage en paragraphes...")
        self.paragraphs = []
        self.source_map = []
        for fname, text in self.texts_by_file.items():
            paras = split_text_into_paragraphs(text)
            self.paragraphs.extend(paras)
            self.source_map.extend([fname] * len(paras))
        
        print(f" {len(self.paragraphs)} paragraphes extraits.")
        
        print(" Calcul des embeddings...")
        self.embedder = Embedder()
        embeddings = self.embedder.encode(self.paragraphs)
        
        print(" Indexation...")
        self.indexer = Indexer(embeddings.shape[1])
        self.indexer.add(embeddings, self.paragraphs)

    def query(self, question: str, top_k=5):
        print(f" Recherche pour : {question}")
        q_emb = self.embedder.encode([question])
        results = self.indexer.search(q_emb, top_k=top_k)

        for res in results:
            idx = self.paragraphs.index(res["text"])
            res["source_file"] = self.source_map[idx]
        return results

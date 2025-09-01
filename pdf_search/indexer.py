import faiss
import numpy as np

class Indexer:
    def __init__(self, dim: int):
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, embeddings: np.ndarray, texts: list[str]):
        self.index.add(embeddings)
        self.texts = texts

    def search(self, query_emb: np.ndarray, top_k=5):
        distances, indices = self.index.search(query_emb, top_k)
        results = []
        for idx, dist in zip(indices[0], distances[0]):
            results.append({
                "text": self.texts[idx],
                "distance": dist,
                "confidence_score": max(0, 1 - dist / 10)  # score simple basé sur distance
            })
        return results

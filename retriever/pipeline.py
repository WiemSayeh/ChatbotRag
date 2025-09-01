import yaml
from retriever.document_loader import load_documents
from retriever.embedder import get_embedder
from retriever.vector_store import get_vectorstore
from retriever.rag_chain import get_rag_chain
from retriever.fusion import fuse_answer

def load_config(path="config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

config = load_config()
embedder = get_embedder(config["embedding_model"])
documents = load_documents(config["articles_path"])
db = get_vectorstore(documents, embedder, config["vector_db_path"])
retriever = db.as_retriever(search_kwargs={"k": config["retriever"]["top_k"]})

# Modifie ici pour récupérer aussi le llm séparément
qa_chain, llm = get_rag_chain(config["llm"], retriever)

def run_rag_pipeline(query: str) -> str:
    docs = retriever.get_relevant_documents(query)
    answer = fuse_answer(llm, docs, query)
    return answer

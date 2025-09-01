from langchain_community.vectorstores import Chroma
from langchain.text_splitter import CharacterTextSplitter

def get_vectorstore(documents, embedder, persist_path: str):
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = splitter.split_documents(documents)
    return Chroma.from_documents(docs, embedder, persist_directory=persist_path)

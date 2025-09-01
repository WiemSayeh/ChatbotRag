from langchain_ollama import OllamaLLM
from langchain.chains import RetrievalQA

def get_rag_chain(llm_name: str, retriever):
    llm = OllamaLLM(model=llm_name)
    chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return chain, llm

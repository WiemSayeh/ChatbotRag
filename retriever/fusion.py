from agent.web_search_agent import duckduckgo_search_tool

def fuse_answer(llm, docs, query: str):
    context = "\n\n".join([d.page_content for d in docs])

    if len(context.strip()) < 500:
        print("📡 Recherche complémentaire sur le Web...")
        web_context = duckduckgo_search_tool(query)
        context += "\n\n[Contenu Web Complémentaire]\n" + web_context

    prompt = f"""Voici des documents (locaux et Web) :\n{context}\n\nQuestion : {query}\nRéponse :"""
    return llm.invoke(prompt)

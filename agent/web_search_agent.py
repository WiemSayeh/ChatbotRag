from duckduckgo_search import DDGS
from langchain.tools import Tool

def duckduckgo_search_tool(query: str) -> str:
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        if not results:
            return "Aucun résultat trouvé sur le Web."
        return "\n".join([f"- {r['title']}: {r['body']}" for r in results])

web_search_tool = Tool(
    name="WebSearch",
    func=duckduckgo_search_tool,
    description="Recherche des informations récentes en ligne via DuckDuckGo."
)

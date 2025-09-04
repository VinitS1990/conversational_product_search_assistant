import json
from langchain.agents import Tool
from app.services.index_service import search_products

def _tool_catalog_search(query: str) -> str:
    """
    Search products in FAISS index and return structured JSON.
    The JSON array contains objects with:
      id, title, description, category, price
    """
    results = search_products(query, k=3)
    print("results")
    print(results)
    return json.dumps(results, ensure_ascii=False)
    #return results

catalog_search_tool = Tool(
    name="CatalogSearch",
    func=_tool_catalog_search,
    description=(
        "Search products in the catalog. "
        "Input: user query (string). "
        "Output: JSON array of products with fields: id, title, description, category, price."
    )
)

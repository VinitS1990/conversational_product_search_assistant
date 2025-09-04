import json
from typing import Dict, Any, List
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent
from app.config import OPENAI_API_KEY
from app.tools.catalog_search_tool import catalog_search_tool

async def search_products(query: str) -> Dict[str, Any]:
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0,api_key=OPENAI_API_KEY)
    agent = initialize_agent(
        tools=[catalog_search_tool],
        llm=llm,
        agent_type="zero-shot-react-description",
        verbose=False,
    )

    prompt = f"""
You are a helpful shopping assistant. 
When using the CatalogSearch tool, always return results strictly as JSON array 
with fields: id, title, description, category, price. 
Do not add any extra text outside JSON.

User query:
{query}
"""

    out = await agent.ainvoke(prompt)

    # Extract only the model's final answer
    answer_text = out["output"]

    # Try to parse JSON if it's valid
    try:
        parsed = json.loads(answer_text)
        return {"products": parsed}
    except json.JSONDecodeError:
        # fallback if LLM returned plain text instead of JSON
        return {"answer": answer_text}

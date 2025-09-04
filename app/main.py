from fastapi import FastAPI
from app.api import search_routes

app = FastAPI(title="Agentic E-commerce: Conversational Shopping")

# Register routers
app.include_router(search_routes.router, prefix="")
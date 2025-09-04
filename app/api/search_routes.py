from fastapi import APIRouter
from pydantic import BaseModel
from app.services.search_service import search_products

router = APIRouter()

class SearchRequest(BaseModel):
    query: str

@router.post("/search")
async def search_endpoint(req: SearchRequest):
    result = await search_products(req.query)
    return result

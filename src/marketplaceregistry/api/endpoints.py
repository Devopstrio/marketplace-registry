from collections.abc import AsyncGenerator
from typing import Annotated

import httpx
from fastapi import APIRouter, Depends, HTTPException

from marketplaceregistry.core.federator import MarketplaceFederator
from marketplaceregistry.models.schemas import GlobalSearchResult

router = APIRouter()

async def get_federator() -> AsyncGenerator[MarketplaceFederator, None]:
    async with httpx.AsyncClient() as client:
        federator = MarketplaceFederator(client)
        yield federator

@router.get("/search", response_model=GlobalSearchResult)
async def search_marketplaces(
    query: str,
    federator: Annotated[MarketplaceFederator, Depends(get_federator)]
) -> GlobalSearchResult:
    try:
        result = await federator.search_global(query)
        return GlobalSearchResult(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e

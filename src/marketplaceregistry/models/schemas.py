from typing import Any

from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str

class GlobalSearchResult(BaseModel):
    agents: list[dict[str, Any]]
    models: list[dict[str, Any]]
    tools: list[dict[str, Any]]
    workflows: list[dict[str, Any]]
    prompts: list[dict[str, Any]]
    total_results: int

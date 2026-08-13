from unittest.mock import AsyncMock

import httpx
import pytest
from fastapi.testclient import TestClient

from marketplaceregistry.api.endpoints import get_federator
from marketplaceregistry.core.federator import MarketplaceFederator
from marketplaceregistry.main import app

client = TestClient(app)

def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200

@pytest.mark.asyncio
async def test_search_marketplaces() -> None:
    mock_client = AsyncMock(spec=httpx.AsyncClient)
    federator = MarketplaceFederator(mock_client)
    
    app.dependency_overrides[get_federator] = lambda: federator
    
    response = client.get("/v1/registry/search?query=security")
    assert response.status_code == 200
    data = response.json()
    assert data["total_results"] == 5
    assert len(data["agents"]) == 1
    assert data["agents"][0]["name"] == "Security Agent"
    assert len(data["models"]) == 1
    assert data["models"][0]["name"] == "Llama-3-Corp"

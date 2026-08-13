import structlog
import uvicorn
from fastapi import FastAPI

from marketplaceregistry.api.endpoints import router as registry_router

logger = structlog.get_logger()

app = FastAPI(
    title="Global Marketplace Registry",
    description="Unified API Gateway and Federation Layer for the DevopsTrio Ecosystem",
    version="1.0.0"
)

app.include_router(registry_router, prefix="/v1/registry", tags=["Global Registry"])

@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}

def start() -> None:
    logger.info("Starting Global Marketplace Registry on 0.0.0.0:8013")
    uvicorn.run("marketplaceregistry.main:app", host="0.0.0.0", port=8013, reload=True)

if __name__ == "__main__":
    start()

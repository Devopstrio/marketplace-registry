<div align="center">
  <img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" alt="Devopstrio Logo" height="60">
</div>

<h1 align="center">Global Marketplace Registry</h1>

<p align="center">
  <strong>Unified API Gateway and Federation Layer for the DevopsTrio Ecosystem</strong>
</p>

---

## 1. Executive Summary

The DevopsTrio Agent Ecosystem consists of highly specialized, decoupled microservice registries (Agent Marketplace, Model Marketplace, Tool Marketplace, Workflow Marketplace, and Prompt Marketplace). 

The **Global Marketplace Registry** serves as the API Gateway and Federation Layer. Instead of requiring users to query 5 different internal services, this gateway exposes a single `/v1/registry/search` endpoint. Using asynchronous parallel requests, it scatters the search query across all underlying microservices and aggregates the results into a unified catalog payload.

---

## 2. High-Level Design (HLD)

<div align="center">
  <img src="./docs/assets/marketplace_registry_architecture.jpg" alt="Global Marketplace Registry Architecture Diagram" width="600">
  <br/>
  <em>Figure 1: Enterprise Users querying the API Gateway, which federates discovery requests to the specialized Marketplaces.</em>
</div>

### Operational Flow
1. **Unified Query**: A Platform Engineer wants to build a new automation. They query the API Gateway for `query="security"` (`GET /v1/registry/search?query=security`).
2. **Federation**: The Gateway uses `httpx.AsyncClient` and `asyncio.gather` to concurrently query:
   - `agent-marketplace` for security personas.
   - `tool-marketplace` for AWS vulnerability scanners.
   - `prompt-marketplace` for OWASP audit instructions.
   - `workflow-marketplace` for SOC2 compliance DAGs.
   - `model-marketplace` for secure foundational models.
3. **Aggregation**: It aggregates the payload and returns it to the user.

---

## 3. Low-Level Design (LLD)

### 3.1 Tech Stack
* **Framework**: FastAPI (Python 3.12)
* **Federation**: `httpx` and `asyncio.gather`
* **Testing**: PyTest with robust Mocking.

### 3.2 Folder Architecture

```mermaid
graph TD
    A[marketplace-registry] --> B(.github/)
    A --> C(docs/)
    A --> D(src/marketplaceregistry/)
    A --> E(tests/)
    A --> F[pyproject.toml]
    D --> G(api/)
    D --> H(core/)
    D --> I(models/)
    H --> J[federator.py]
    G --> L[endpoints.py]
```

---

## 4. API Specification

### 4.1 Unified Global Search
```bash
curl -X GET "http://localhost:8013/v1/registry/search?query=security"
```
**Response**:
```json
{
  "agents": [
    {
      "id": "a1",
      "name": "Security Agent"
    }
  ],
  "models": [
    {
      "id": "m1",
      "name": "Llama-3-Corp"
    }
  ],
  "tools": [
    {
      "id": "t1",
      "name": "AWS Scanner"
    }
  ],
  "workflows": [
    {
      "id": "w1",
      "name": "Patching DAG"
    }
  ],
  "prompts": [
    {
      "id": "p1",
      "name": "Code Audit Prompt"
    }
  ],
  "total_results": 5
}
```

---

## 5. Quickstart

Run the API Gateway locally:

```bash
docker-compose up -d --build
```

<hr>
<p align="center">
  <br>
  <i>Federating the Future of AI.</i>
  <br>
  <b><a href="https://devopstrio.com">© 2026 DevopsTrio Consulting. All rights reserved.</a></b>
</p>

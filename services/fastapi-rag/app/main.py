import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="ai-reliability-rag-service", version="0.1.0")

DOTNET_SERVICE_URL = os.getenv("DOTNET_SERVICE_URL", "http://dotnet-core:8080")


class QueryRequest(BaseModel):
    prompt: str


@app.get("/health")
async def health():
    return {"status": "ok", "service": "fastapi-rag"}


@app.post("/query")
async def query(req: QueryRequest):
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            resp = await client.get(f"{DOTNET_SERVICE_URL}/context", params={"q": req.prompt})
            resp.raise_for_status()
            context_data = resp.json()
        except httpx.HTTPError as exc:
            raise HTTPException(status_code=502, detail=f"Downstream .NET error: {exc}")

    return {
        "prompt": req.prompt,
        "context": context_data,
        "answer": "Stubbed response — local LLM runtime wires in during Days 31-60."
    }

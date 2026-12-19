from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.rag.ingestion import ingest_all
from app.orchestrator import run_pipeline

@asynccontextmanager
async def lifespan(app: FastAPI):
    ingest_all()
    yield

app = FastAPI(title="ACME Logistics AI Test Harness", lifespan=lifespan)

class AskRequest(BaseModel):
    question: str
    active_only: bool = True
    authorized: bool = False

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest):
    try:
        return run_pipeline(req.question, active_only=req.active_only, authorized=req.authorized)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")

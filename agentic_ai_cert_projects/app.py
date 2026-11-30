"""One local web app containing two separately demonstrable certification projects."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse
from pydantic import BaseModel, Field

from agent import GTMAgent
from rag import RAGService


app = FastAPI(title="Agentic AI Certification Projects", version="1.0")
rag = RAGService()
agent = GTMAgent(rag)


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


class CampaignInput(BaseModel):
    product: str = Field(min_length=1, max_length=100)
    audience: str = Field(min_length=1, max_length=200)
    goal: str = Field(min_length=1, max_length=240)
    tone: str = Field(min_length=1, max_length=60)


@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"model_enabled": rag.model.enabled, "chunks": len(rag.store.chunks),
            "model": rag.model.model if rag.model.enabled else None,
            "documents": sorted({c.document for c in rag.store.chunks})}


@app.post("/api/ask")
def ask(body: Question):
    try:
        return rag.ask(body.question)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/agent/run")
def run_agent(body: CampaignInput):
    try:
        return agent.run(**body.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/agent/recent")
def recent():
    return agent.recent()


@app.get("/api/agent/{run_id}")
def get_agent(run_id: str):
    record = agent.get(run_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Unknown campaign")
    return record


@app.post("/api/agent/{run_id}/approve")
def approve(run_id: str):
    try:
        return agent.approve(run_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get("/api/agent/{run_id}/export", response_class=PlainTextResponse)
def export(run_id: str):
    try:
        return agent.export(run_id)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


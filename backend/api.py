from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schemas
import db
import langchain_rag

router = APIRouter()

def get_db():
    database = db.SessionLocal()
    try:
        yield database
    finally:
        database.close()

@router.post("/incident_reports/", response_model=schemas.IncidentReport)
def create_incident_report(report: schemas.IncidentReportCreate, database: Session = Depends(get_db)):
    return crud.create_incident_report(database, report)

@router.get("/incident_reports/", response_model=list[schemas.IncidentReport])
def read_incident_reports(skip: int = 0, limit: int = 100, database: Session = Depends(get_db)):
    return crud.get_incident_reports(database, skip=skip, limit=limit)


# --- RAG Endpoints ---
from fastapi import Body
from typing import Dict, Any

@router.post("/rag/ingest/")
def ingest_doc(text: str = Body(...), metadata: Dict[str, Any] = Body(default={})):
    langchain_rag.ingest_document(text, metadata)
    return {"status": "ingested"}

@router.post("/rag/chat/")
def rag_chat(query: str = Body(...), filters: Dict[str, Any] = Body(default={})):
    results = langchain_rag.retrieve(query, filters)
    context = [r["text"] for r in results]
    answer = langchain_rag.summarize(context + [query]) if context else "No relevant data found."
    return {"answer": answer, "context": context}

@router.post("/rag/summary/")
def rag_summary(filters: Dict[str, Any] = Body(default={})):
    # Retrieve all docs matching filters
    results = langchain_rag.retrieve("", filters, top_k=20)
    texts = [r["text"] for r in results]
    summary = langchain_rag.summarize(texts) if texts else "No data to summarize."
    return {"summary": summary, "count": len(texts)}

@router.post("/rag/analytics/")
def rag_analytics(filters: Dict[str, Any] = Body(default={}), n_clusters: int = 3):
    results = langchain_rag.retrieve("", filters, top_k=50)
    texts = [r["text"] for r in results]
    clusters = langchain_rag.cluster_issues(texts, n_clusters) if texts else {}
    return {"clusters": clusters, "count": len(texts)}

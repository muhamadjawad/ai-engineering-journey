from itertools import count

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Lesson 1: path, query, body")


class DocumentIn(BaseModel):
    title: str = Field(min_length=3)
    text: str


class DocumentOut(DocumentIn):
    id: int


documents: dict[int, DocumentOut] = {}  # fake database, clears on restart
next_id = count(1)  # gives 1, 2, 3...


# BODY: sending data
@app.post("/documents", status_code=201)
async def create_document(body: DocumentIn) -> DocumentOut:
    doc = DocumentOut(id=next(next_id), title=body.title, text=body.text)
    documents[doc.id] = doc
    return doc


# QUERY: filter or limit a list
@app.get("/documents")
async def list_documents(limit: int = Query(10, ge=1, le=100)) -> list[DocumentOut]:
    return list(documents.values())[:limit]


# PATH: one specific item
@app.get("/documents/{doc_id}")
async def get_document(doc_id: int) -> DocumentOut:
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")
    return documents[doc_id]


# PATH: delete one item
@app.delete("/documents/{doc_id}", status_code=204)
async def delete_document(doc_id: int) -> None:
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")
    del documents[doc_id]
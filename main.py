from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO
from pydantic import BaseModel
from uuid import uuid4

from chunking import split_text
from embeddings import get_embeddings
from search import cosine_similarity
from llm import generate_answer
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="AI Document Assistant")

documents = {}


class SearchRequest(BaseModel):
    document_id: str
    question: str


@app.get("/")
def home():
    return FileResponse(
        Path(__file__).with_name("index.html")
    )

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are supported")

    content = file.file.read()

    try:
        reader = PdfReader(BytesIO(content))

        chunks = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()

            if text:
                for chunk in split_text(text):
                    chunks.append({
                        "page": page_number,
                        "text": chunk
                    })

    except Exception:
        raise HTTPException(400, "Invalid PDF file")

    if not chunks:
        raise HTTPException(422, "No extractable text found")

    vectors = get_embeddings(
        [chunk["text"] for chunk in chunks]
    )

    document_id = str(uuid4())

    documents[document_id] = {
        "chunks": chunks,
        "vectors": vectors
    }

    return {
        "document_id": document_id,
        "filename": file.filename,
        "pages": len(reader.pages),
        "total_chunks": len(chunks)
    }


@app.post("/search")
def search_document(request: SearchRequest):

    if request.document_id not in documents:
        raise HTTPException(404, "Document not found")

    if not request.question.strip():
        raise HTTPException(400, "Question cannot be empty")

    document = documents[request.document_id]

    question_vector = get_embeddings(
        [request.question]
    )[0]

    results = []

    for chunk, vector in zip(
        document["chunks"],
        document["vectors"]
    ):
        score = cosine_similarity(question_vector, vector)

        results.append({
            "page": chunk["page"],
            "text": chunk["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return {
        "question": request.question,
        "results": results[:3]
    }

@app.post("/ask")
def ask_document(request: SearchRequest):

    search_result = search_document(request)
    results = search_result["results"]

    answer = generate_answer(
        request.question,
        results
    )

    return {
        "question": request.question,
        "answer": answer,
        "sources": results
    }
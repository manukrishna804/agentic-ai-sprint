import os
import time
import uuid
import asyncio
from contextlib import asynccontextmanager
from evaluation.evaluate_retrieval import evaluate_retrieval

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

load_dotenv()

from app.ingestion.pdf_loader import extract_pdf_content
from app.ingestion.text_splitter import split_documents
from app.retrieval.vector_store import add_documents
from app.retrieval.rag_pipeline import answer_question
from app.sessions.session_manager import (
    create_session,
    get_session,
    update_session,
    add_chat_message,
    delete_session,
    cleanup_expired_sessions
)


MAX_FILE_SIZE = 20 * 1024 * 1024
CLEANUP_INTERVAL_SECONDS = 60


async def cleanup_worker():
    """Periodically remove expired sessions."""

    while True:
        await asyncio.sleep(CLEANUP_INTERVAL_SECONDS)

        try:
            deleted = cleanup_expired_sessions()

            if deleted:
                print(f"Expired sessions removed: {deleted}")

        except Exception as error:
            print(f"Session cleanup error: {error}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    cleanup_task = asyncio.create_task(cleanup_worker())

    yield

    cleanup_task.cancel()

    try:
        await cleanup_task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="DocuMind AI - Advanced RAG",
    description="Session-based PDF Question Answering System",
    version="2.0.0",
    lifespan=lifespan
)


origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173"
)

allowed_origins = [
    origin.strip()
    for origin in origins.split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    session_id: str
    question: str


class EndSessionRequest(BaseModel):
    session_id: str


@app.get("/")
def root():
    return {
        "message": "Welcome to DocuMind AI",
        "status": "running",
        "version": "2.0.0"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "DocuMind AI Backend"
    }


@app.post("/api/sessions/create")
def create_user_session():

    session_id = create_session()

    return {
        "session_id": session_id,
        "message": "Session created successfully."
    }


@app.post("/api/documents/upload")
async def upload_pdf(
    session_id: str = Form(...),
    file: UploadFile = File(...)
):

    start_time = time.perf_counter()

    try:

        session = get_session(session_id)

        if session is None:
            raise HTTPException(
                status_code=404,
                detail="Session not found or expired. Create a new session."
            )

        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        pdf_bytes = await file.read(MAX_FILE_SIZE + 1)

        if not pdf_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        if len(pdf_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds the 20 MB limit."
            )

        document_id = str(uuid.uuid4())

        # Extract PDF directly from memory.
        extraction_start = time.perf_counter()

        pages = extract_pdf_content(pdf_bytes)

        extraction_time = time.perf_counter() - extraction_start

        # Release our reference to the original PDF bytes.
        del pdf_bytes

        if not pages or not any(
            page["content"].strip() for page in pages
        ):
            raise HTTPException(
                status_code=400,
                detail="No readable text found. Scanned PDFs require OCR."
            )

        # Split extracted text into chunks.
        chunking_start = time.perf_counter()

        chunks = split_documents(
            pages=pages,
            document_id=document_id,
            filename=file.filename
        )

        chunking_time = time.perf_counter() - chunking_start

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Unable to generate document chunks."
            )

        # Generate embeddings and store in ephemeral ChromaDB.
        embedding_start = time.perf_counter()

        stored_chunks = add_documents(chunks)

        embedding_time = time.perf_counter() - embedding_start

        # Associate document with the session.
        updated = update_session(
            session_id,
            document_id=document_id,
            filename=file.filename,
            chat_history=[]
        )

        if not updated:
            from app.retrieval.vector_store import delete_document
            delete_document(document_id)

            raise HTTPException(
                status_code=404,
                detail="Session expired during document processing."
            )

        total_time = time.perf_counter() - start_time

        return {
            "message": "PDF processed successfully.",
            "session_id": session_id,
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": stored_chunks,
            "status": "processed",
            "processing_metrics": {
                "extraction_time_seconds": round(extraction_time, 3),
                "chunking_time_seconds": round(chunking_time, 3),
                "embedding_time_seconds": round(embedding_time, 3),
                "total_processing_time_seconds": round(total_time, 3)
            }
        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )

    finally:
        await file.close()


@app.post("/api/chat/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    session = get_session(request.session_id)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found or expired."
        )

    document_id = session.get("document_id")

    if not document_id:
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF before asking questions."
        )

    try:

        add_chat_message(
            request.session_id,
            "user",
            request.question
        )

        result = answer_question(
            question=request.question,
            document_id=document_id,
            chat_history=session["chat_history"][:-1]
        )

        add_chat_message(
            request.session_id,
            "assistant",
            result["answer"]
        )

        result["session_id"] = request.session_id

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {str(error)}"
        )


@app.post("/api/sessions/end")
def end_user_session(request: EndSessionRequest):

    deleted = delete_session(request.session_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Session not found or already deleted."
        )

    return {
        "message": "Session and associated document data deleted.",
        "session_id": request.session_id,
        "deleted": True
    }
@app.post("/api/evaluation/run")
def run_retrieval_evaluation(request: EndSessionRequest):

    session = get_session(request.session_id)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found or expired."
        )

    document_id = session.get("document_id")

    if not document_id:
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF before running evaluation."
        )

    try:

        results = evaluate_retrieval(
            document_id=document_id,
            k=4
        )

        return results

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Evaluation failed: {str(error)}"
        )
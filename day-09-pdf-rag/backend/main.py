
import os
import uuid
import time
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# --------------------------------------------------
# ENVIRONMENT CONFIGURATION
# --------------------------------------------------

load_dotenv()

# Import application modules
from app.ingestion.pdf_loader import extract_pdf_content
from app.ingestion.text_splitter import split_documents
from app.retrieval.vector_store import add_documents
from app.retrieval.rag_pipeline import answer_question


# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

app = FastAPI(
    title="DocuMind AI",
    description="PDF Question Answering System using RAG",
    version="1.0.0"
)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

# Configure allowed frontend URLs through environment variables.
# Example:
# CORS_ORIGINS=http://localhost:5173,https://your-app.vercel.app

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


# --------------------------------------------------
# BACKEND DIRECTORIES
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

# Local default: backend/data/uploads
# Production: configure UPLOAD_DIR to Render persistent disk

UPLOAD_DIR = Path(
    os.getenv(
        "UPLOAD_DIR",
        str(BASE_DIR / "data" / "uploads")
    )
)

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Maximum upload size: 20 MB
MAX_FILE_SIZE = 20 * 1024 * 1024


# --------------------------------------------------
# REQUEST SCHEMAS
# --------------------------------------------------

class QuestionRequest(BaseModel):
    document_id: str
    question: str


# --------------------------------------------------
# ROOT ENDPOINT
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "Welcome to DocuMind AI",
        "status": "running",
        "version": "1.0.0"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "DocuMind AI Backend"
    }


# --------------------------------------------------
# PDF UPLOAD ENDPOINT
# --------------------------------------------------

@app.post("/api/documents/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = None

    try:

        # ------------------------------------------
        # VALIDATE PDF
        # ------------------------------------------

        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        # Read uploaded file
        file_content = await file.read()

        # Validate empty file
        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        # Validate file size
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail="File size exceeds the 20 MB limit."
            )

        # ------------------------------------------
        # GENERATE DOCUMENT ID
        # ------------------------------------------

        document_id = str(uuid.uuid4())

        unique_filename = f"{document_id}.pdf"

        # ------------------------------------------
        # SAVE PDF
        # ------------------------------------------

        upload_start = time.perf_counter()

        file_path = UPLOAD_DIR / unique_filename

        with open(file_path, "wb") as pdf_file:
            pdf_file.write(file_content)

        save_time = time.perf_counter() - upload_start

        print(f"\nPDF Save Time: {save_time:.2f} seconds")

        # ------------------------------------------
        # STEP 1: EXTRACT PDF CONTENT
        # ------------------------------------------

        extraction_start = time.perf_counter()

        pages = extract_pdf_content(str(file_path))

        extraction_time = (
            time.perf_counter() - extraction_start
        )

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No content could be extracted from this PDF."
            )

        # Check readable text
        if not any(page["content"].strip() for page in pages):
            raise HTTPException(
                status_code=400,
                detail="This PDF contains no extractable text. Scanned PDFs require OCR."
            )

        print(f"PDF Extraction: {extraction_time:.2f} seconds")

        # ------------------------------------------
        # STEP 2: SPLIT TEXT INTO CHUNKS
        # ------------------------------------------

        chunking_start = time.perf_counter()

        chunks = split_documents(
            pages=pages,
            document_id=document_id,
            filename=file.filename
        )

        chunking_time = (
            time.perf_counter() - chunking_start
        )

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Unable to generate text chunks from this PDF."
            )

        print(f"Text Chunking: {chunking_time:.2f} seconds")

        # ------------------------------------------
        # STEP 3: GENERATE EMBEDDINGS
        #          AND STORE IN CHROMADB
        # ------------------------------------------

        embedding_start = time.perf_counter()

        stored_chunks = add_documents(chunks)

        embedding_storage_time = (
            time.perf_counter() - embedding_start
        )

        print(
            f"Embedding + ChromaDB Storage: "
            f"{embedding_storage_time:.2f} seconds"
        )

        # ------------------------------------------
        # TOTAL PROCESSING TIME
        # ------------------------------------------

        total_processing_time = (
            save_time
            + extraction_time
            + chunking_time
            + embedding_storage_time
        )

        print("\n========== UPLOAD PERFORMANCE ==========")

        print(f"PDF Save: {save_time:.2f}s")
        print(f"Extraction: {extraction_time:.2f}s")
        print(f"Chunking: {chunking_time:.2f}s")
        print(f"Embedding + Storage: {embedding_storage_time:.2f}s")
        print(f"Total Processing: {total_processing_time:.2f}s")

        print("=========================================\n")

        # ------------------------------------------
        # SUCCESS RESPONSE
        # ------------------------------------------

        return {
            "message": "PDF uploaded and processed successfully.",
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": stored_chunks,
            "status": "processed",
            "processing_metrics": {
                "save_time_seconds": round(save_time, 3),
                "extraction_time_seconds": round(extraction_time, 3),
                "chunking_time_seconds": round(chunking_time, 3),
                "embedding_storage_time_seconds": round(
                    embedding_storage_time, 3
                ),
                "total_processing_time_seconds": round(
                    total_processing_time, 3
                )
            }
        }

    except HTTPException:
        raise

    except Exception as e:

        # Remove partially processed upload if an error occurs
        if file_path is not None and file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )

    finally:
        await file.close()


# --------------------------------------------------
# CHAT / QUESTION ANSWERING ENDPOINT
# --------------------------------------------------

@app.post("/api/chat/ask")
def ask_question(request: QuestionRequest):

    # Validate question
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Validate document ID
    if not request.document_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Document ID is required."
        )

    try:

        # Run RAG pipeline
        result = answer_question(
            question=request.question,
            document_id=request.document_id
        )

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {str(e)}"
        )

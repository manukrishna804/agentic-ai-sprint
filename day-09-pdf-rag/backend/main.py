import os
import uuid
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Load environment variables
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

# CORS configuration for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Backend directories
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "data" / "uploads"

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

    # Validate file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:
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

        # Generate unique document ID
        document_id = str(uuid.uuid4())

        # Generate unique filename
        unique_filename = f"{document_id}.pdf"

        # Save PDF
        file_path = UPLOAD_DIR / unique_filename

        with open(file_path, "wb") as pdf_file:
            pdf_file.write(file_content)

        # ------------------------------------------
        # STEP 1: EXTRACT PDF CONTENT
        # ------------------------------------------

        pages = extract_pdf_content(str(file_path))

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No content could be extracted from this PDF."
            )

        # Check whether the PDF contains readable text
        if not any(page["content"].strip() for page in pages):
            raise HTTPException(
                status_code=400,
                detail="This PDF contains no extractable text. Scanned PDFs require OCR."
            )

        # ------------------------------------------
        # STEP 2: SPLIT TEXT INTO CHUNKS
        # ------------------------------------------

        chunks = split_documents(
            pages=pages,
            document_id=document_id,
            filename=file.filename
        )

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Unable to generate text chunks from this PDF."
            )

        # ------------------------------------------
        # STEP 3: STORE CHUNKS IN CHROMADB
        # ------------------------------------------

        stored_chunks = add_documents(chunks)

        # ------------------------------------------
        # SUCCESS RESPONSE
        # ------------------------------------------

        return {
            "message": "PDF uploaded and processed successfully.",
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": stored_chunks,
            "status": "processed"
        }

    except HTTPException:
        raise

    except Exception as e:
        # Remove partially processed upload if an error occurs
        if "file_path" in locals() and file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )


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

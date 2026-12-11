import os
import uuid

from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException

from app.ingestion.pdf_loader import extract_pdf_content


app = FastAPI(
    title="DocuMind AI",
    description="PDF Question Answering System using RAG",
    version="1.0.0"
)


UPLOAD_DIR = Path("data/uploads")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():

    return {
        "message": "Welcome to DocuMind AI API",
        "status": "Running"
    }


@app.post("/api/documents/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # 1. Validate file extension

    if Path(file.filename).suffix.lower() != ".pdf":

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # 2. Generate unique filename

    unique_filename = f"{uuid.uuid4()}.pdf"

    file_path = UPLOAD_DIR / unique_filename

    try:

        # 3. Read uploaded file

        file_content = await file.read()

        # 4. Validate file size (20 MB maximum)

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty"
            )

        if len(file_content) > 20 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="PDF size cannot exceed 20 MB"
            )

        # 5. Save PDF

        with open(file_path, "wb") as pdf_file:

            pdf_file.write(file_content)

        # 6. Extract PDF content

        pages = extract_pdf_content(str(file_path))

        if not any(page["content"].strip() for page in pages):

            raise HTTPException(
                status_code=400,
                detail="No extractable text found in PDF"
            )

        # 7. Calculate total pages

        total_pages = len(pages)

        # 8. Return response

        return {

            "message": "PDF uploaded and processed successfully",

            "filename": file.filename,

            "document_id": unique_filename.replace(".pdf", ""),

            "total_pages": total_pages,

            "pages": pages

        }

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )

    finally:

        await file.close()
import logging

from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
    Depends
)

from rag_service.schemas import (
    QuestionRequest,
    QuestionResponse
)

from rag_service.retrieval import retrieve_answer

from rag_service.vector_store import (
    add_document,
    list_documents,
    delete_document,
    get_collection
)

from rag_service.dependencies import (
    get_current_user,
    require_admin
)


app = FastAPI(
    title="ResolveAI RAG Service",
    version="0.3.0"
)

logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 5 * 1024 * 1024


@app.get("/")
def home():
    return {
        "message": "RAG service running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post(
    "/ask",
    response_model=QuestionResponse
)
def ask(
    data: QuestionRequest,
    user=Depends(get_current_user)
):

    try:

        return retrieve_answer(
            data.question,
            data.top_k
        )

    except Exception:

        logger.exception("RAG request failed")

        raise HTTPException(
            status_code=503,
            detail="Question answering temporarily unavailable"
        )


@app.post("/upload", status_code=201)
def upload(
    file: UploadFile = File(...),
    user=Depends(require_admin)
):

    filename = Path(
        file.filename or ""
    ).name

    if Path(filename).suffix.lower() not in {
        ".pdf", ".txt"
    }:

        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    content = file.file.read(
        MAX_FILE_SIZE + 1
    )

    if len(content) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=413,
            detail="File exceeds 5 MB limit"
        )

    try:

        count = add_document(
            filename,
            content
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        logger.exception(
            "Document indexing failed"
        )

        raise HTTPException(
            status_code=500,
            detail="Document indexing failed"
        )

    return {
        "filename": filename,
        "chunks": count
    }


@app.get("/documents")
def documents(
    user=Depends(get_current_user)
):

    return {
        "documents": list_documents()
    }


@app.delete("/documents/{filename}")
def remove_document(
    filename: str,
    user=Depends(require_admin)
):

    if not delete_document(filename):

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return {
        "message": "Document deleted"
    }



@app.get("/ready")
def readiness():
    try:
        collection = get_collection()
        count = collection.count()

        return {
            "status": "ready",
            "vector_store": "connected",
            "indexed_chunks": count
        }

    except Exception:
        logger.exception("Vector store readiness check failed")
        raise HTTPException(
            status_code=503,
            detail="Vector store unavailable"
        )


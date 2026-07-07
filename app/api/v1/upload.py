from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.document_service import DocumentService

router = APIRouter(
    prefix="/api/v1/upload",
    tags=["Upload"],
)

document_service = DocumentService()


@router.post("/")
async def upload_document(
    file: UploadFile = File(...),
):
    try:
        return document_service.process_document(file)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
from fastapi import APIRouter


from app.api.v1.upload import router as upload_router
from app.api.v1.chat import router as chat_router
from app.api.v1.report import router as report_router
router = APIRouter()

router.include_router(upload_router)
router.include_router(chat_router)
router.include_router(report_router)
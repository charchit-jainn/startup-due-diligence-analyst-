from fastapi import APIRouter

from app.models.schemas import (
    StartupAnalysisRequest,
    StartupAnalysisResponse,
)

router = APIRouter(
    prefix="/api/v1/startup",
    tags=["Startup"],
)


@router.post(
    "/analyze",
    response_model=StartupAnalysisResponse,
    summary="Analyze a startup",
)
async def analyze_startup(
    request: StartupAnalysisRequest,
) -> StartupAnalysisResponse:
    """
    Accept a startup analysis request.

    Currently returns a placeholder response.
    The full AI-powered analysis pipeline will be implemented later.
    """
    return StartupAnalysisResponse(
        startup_name=request.startup_name,
        status="accepted",
        message="Analysis request received.",
    )
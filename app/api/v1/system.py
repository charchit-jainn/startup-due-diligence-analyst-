from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/system",
    tags=["System"],
)


@router.get(
    "/",
    summary="API Information",
)
async def root() -> dict[str, str]:
    """
    Root endpoint for the Startup Due Diligence AI API.
    """
    return {
        "message": "Welcome to Startup Due Diligence AI API"
    }


@router.get(
    "/health",
    summary="Health Check",
)
async def health_check() -> dict[str, str]:
    """
    Health check endpoint.
    """
    return {
        "status": "healthy"
    }
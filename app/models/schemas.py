from pydantic import BaseModel


class StartupAnalysisRequest(BaseModel):
    """
    Request model for startup analysis.
    """

    startup_name: str


class StartupAnalysisResponse(BaseModel):
    """
    Response model for startup analysis.
    """

    startup_name: str
    status: str
    message: str
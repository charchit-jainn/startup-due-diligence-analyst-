from app.models.report_schema import StartupReport
from pydantic import BaseModel


class ReportResponse(BaseModel):
    status: str
    report: StartupReport
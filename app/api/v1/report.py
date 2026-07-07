from fastapi import APIRouter, HTTPException
from app.exports.pdf_generator import PDFGenerator
from app.services.report_service import ReportService
from app.models.report import ReportResponse
from fastapi.responses import FileResponse

router = APIRouter(
    prefix="/api/v1/report",
    tags=["Report"],
)

report_service = ReportService()


@router.post(
    "/",
    response_model=ReportResponse,
)
async def generate_report():
    """
    Generate a complete startup due diligence report.
    """
    try:
        report = report_service.generate_report()

        return ReportResponse(
            status= "success",
            report= report,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
    
@router.get("/pdf")
async def generate_pdf():

    try:

        report = report_service.generate_report()

        pdf_generator = PDFGenerator()

        pdf_path = pdf_generator.generate(report)

        return FileResponse(
            path=pdf_path,
            media_type="application/pdf",
            filename="startup_due_diligence_report.pdf",
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
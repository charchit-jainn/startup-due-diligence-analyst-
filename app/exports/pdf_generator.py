from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from app.models.report_schema import StartupReport


class PDFGenerator:

    def __init__(self):

        self.styles = getSampleStyleSheet()

        self.title_style = ParagraphStyle(
            "TitleStyle",
            parent=self.styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=26,
            textColor=colors.HexColor("#1F3A5F"),
            alignment=TA_CENTER,
            spaceAfter=30,
        )

        self.heading_style = ParagraphStyle(
            "HeadingStyle",
            parent=self.styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=18,
            textColor=colors.HexColor("#2E75B6"),
            spaceBefore=18,
            spaceAfter=10,
        )

        self.body_style = ParagraphStyle(
            "BodyStyle",
            parent=self.styles["BodyText"],
            fontName="Helvetica",
            fontSize=11,
            leading=18,
            spaceAfter=10,
        )

        self.box_style = ParagraphStyle(
            "BoxStyle",
            parent=self.body_style,
            alignment=TA_CENTER,
            fontName="Helvetica-Bold",
            fontSize=12,
            textColor=colors.white,
        )

    def _divider(self):

        return HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#D3D3D3"),
            spaceBefore=6,
            spaceAfter=12,
        )

    def _section(self, title: str, text: str):

        return [
            Paragraph(title, self.heading_style),
            self._divider(),
            Paragraph(text or "Not Available", self.body_style),
            Spacer(1, 0.2 * inch),
        ]

    def _header_footer(self, canvas, doc):

        canvas.saveState()

        canvas.setFont("Helvetica-Bold", 10)
        canvas.setFillColor(colors.HexColor("#1F3A5F"))

        canvas.drawString(
            40,
            810,
            "Startup Due Diligence AI",
        )

        canvas.setFont("Helvetica", 9)

        canvas.drawString(
            40,
            20,
            "CONFIDENTIAL",
        )

        canvas.drawRightString(
            560,
            20,
            f"Page {doc.page}",
        )

        canvas.restoreState()
    def _cover_page(self, report: StartupReport):

        story = []

        story.append(Spacer(1, 1.2 * inch))

        story.append(
            Paragraph(
                "STARTUP DUE DILIGENCE REPORT",
                self.title_style,
            )
        )

        story.append(Spacer(1, 0.4 * inch))

        story.append(
            Paragraph(
                report.startup_name,
                ParagraphStyle(
                    "StartupName",
                    parent=self.styles["Heading1"],
                    alignment=TA_CENTER,
                    fontSize=22,
                    textColor=colors.HexColor("#2E75B6"),
                ),
            )
        )

        story.append(Spacer(1, 0.6 * inch))

        story.append(
            Paragraph(
                "<b>Prepared By</b><br/>Startup Due Diligence AI",
                ParagraphStyle(
                    "Prepared",
                    parent=self.body_style,
                    alignment=TA_CENTER,
                    leading=24,
                ),
            )
        )

        story.append(Spacer(1, 0.4 * inch))

        story.append(
            Paragraph(
                f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y')}",
                ParagraphStyle(
                    "Date",
                    parent=self.body_style,
                    alignment=TA_CENTER,
                ),
            )
        )

        story.append(Spacer(1, 1 * inch))

        confidential = Table(
            [["CONFIDENTIAL"]],
            colWidths=[250],
        )

        confidential.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#C0392B")),
                    ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),
                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                    ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 14),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                    ("TOPPADDING", (0, 0), (-1, -1), 12),
                ]
            )
        )

        story.append(confidential)

        story.append(PageBreak())

        return story

    def _main_sections(self, report: StartupReport):

        story = []

        story.extend(
            self._section(
                "Executive Summary",
                report.executive_summary,
            )
        )

        story.extend(
            self._section(
                "Business Model",
                report.business_model,
            )
        )

        story.extend(
            self._section(
                "Problem Statement",
                report.problem_statement,
            )
        )

        story.extend(
            self._section(
                "Solution Offered",
                report.solution,
            )
        )

        story.extend(
            self._section(
                "Target Market",
                report.target_market,
            )
        )

        story.extend(
            self._section(
                "Revenue Model",
                report.revenue_model,
            )
        )

        story.extend(
            self._section(
                "Competitive Advantages",
                "<br/>".join(
                    f"• {item}"
                    for item in report.competitive_advantages
                ),
            )
        )

        story.extend(
            self._section(
                "Team Assessment",
                report.team_assessment,
            )
        )

        story.extend(
            self._section(
                "Financial Analysis",
                report.financial_analysis,
            )
        )

        return story
    
    def _score_table(self, report: StartupReport):

        scores = report.investment_score

        data = [
            ["Category", "Score (/100)"],
            ["Market Opportunity", scores.market_opportunity],
            ["Team Strength", scores.team_strength],
            ["Product & Technology", scores.product_technology],
            ["Business Model", scores.business_model],
            ["Financial Health", scores.financial_health],
            ["Scalability", scores.scalability],
            ["Competitive Advantage", scores.competitive_advantage],
            ["Execution Risk", scores.execution_risk],
            ["Overall", scores.overall],
        ]

        table = Table(
            data,
            colWidths=[260, 100],
        )

        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
                ]
            )
        )

        return [
            Paragraph("Investment Scorecard", self.heading_style),
            self._divider(),
            table,
            Spacer(1, 0.3 * inch),
        ]

    def _swot_table(self, report: StartupReport):

        swot = report.swot

        def bullet(items):
            if not items:
                return "Not Available"
            return "<br/>".join(f"• {item}" for item in items)

        data = [
            [
                Paragraph("<b>Strengths</b>", self.body_style),
                Paragraph("<b>Weaknesses</b>", self.body_style),
            ],
            [
                Paragraph(bullet(swot.strengths), self.body_style),
                Paragraph(bullet(swot.weaknesses), self.body_style),
            ],
            [
                Paragraph("<b>Opportunities</b>", self.body_style),
                Paragraph("<b>Threats</b>", self.body_style),
            ],
            [
                Paragraph(bullet(swot.opportunities), self.body_style),
                Paragraph(bullet(swot.threats), self.body_style),
            ],
        ]

        table = Table(
            data,
            colWidths=[250, 250],
        )

        table.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAD3")),
                    ("BACKGROUND", (0, 2), (-1, 2), colors.HexColor("#D9EAD3")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )

        return [
            Paragraph("SWOT Analysis", self.heading_style),
            self._divider(),
            table,
            Spacer(1, 0.3 * inch),
        ]

    def _risk_box(self, report: StartupReport):

        risks = report.risks

        text = "<br/>".join(f"• {risk}" for risk in risks)

        table = Table(
            [[Paragraph(text or "No major risks identified.", self.body_style)]],
            colWidths=[500],
        )

        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FDEDEC")),
                    ("BOX", (0, 0), (-1, -1), 1, colors.red),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                    ("TOPPADDING", (0, 0), (-1, -1), 12),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                ]
            )
        )

        return [
            Paragraph("Major Risks", self.heading_style),
            self._divider(),
            table,
            Spacer(1, 0.3 * inch),
        ]

    def _recommendation_box(self, report: StartupReport):

        text = (
            f"<b>Investment Recommendation</b><br/><br/>"
            f"{report.investment_recommendation}"
            f"<br/><br/>"
            f"<b>Confidence Score:</b> {report.confidence_score}%"
        )

        table = Table(
            [[Paragraph(text, self.body_style)]],
            colWidths=[500],
        )

        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF7EA")),
                    ("BOX", (0, 0), (-1, -1), 1, colors.green),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                    ("TOPPADDING", (0, 0), (-1, -1), 12),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                ]
            )
        )

        return [
            Paragraph("Final Recommendation", self.heading_style),
            self._divider(),
            table,
            Spacer(1, 0.3 * inch),
        ]
    def generate(
        self,
        report: StartupReport,
        filename: str = "startup_due_diligence_report.pdf",
    ) -> str:

        output_dir = Path("data/reports")
        output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        pdf_path = output_dir / filename

        document = SimpleDocTemplate(
            str(pdf_path),
            rightMargin=40,
            leftMargin=40,
            topMargin=50,
            bottomMargin=40,
        )

        document.title = f"{report.startup_name} Due Diligence Report"
        document.author = "Startup Due Diligence AI"
        document.subject = "Startup Investment Analysis"

        story = []

        # Cover Page
        story.extend(
            self._cover_page(report)
        )

        # Main Sections
        story.extend(
            self._main_sections(report)
        )

        # Investment Scorecard
        story.extend(
            self._score_table(report)
        )

        # SWOT
        story.extend(
            self._swot_table(report)
        )

        # Risks
        story.extend(
            self._risk_box(report)
        )

        # Recommendation
        story.extend(
            self._recommendation_box(report)
        )

        document.build(
            story,
            onFirstPage=self._header_footer,
            onLaterPages=self._header_footer,
        )

        return str(pdf_path)
import json
from app.services.report_normalizer import ReportNormalizer
from app.models.report_schema import StartupReport
from app.prompts.report_prompt import REPORT_PROMPT
from app.rag.retriever import Retriever
from app.services.llm_service import LLMService
from app.services.report_schema_repair import ReportSchemaRepair

class ReportService:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = LLMService().model

    def generate_report(self) -> StartupReport:

        documents = self.retriever.retrieve(
        query="""
        Provide complete startup information including:

        - Startup name
        - Executive summary
        - Business model
        - Problem statement
        - Solution
        - Target market
        - Revenue model
        - Competitive advantages
        - Team
        - Financials
        - Risks
        - SWOT
        - Investment recommendation
        """,
            k=30,
        )

        context = "\n\n".join(
            doc.page_content for doc in documents
        )

        prompt = REPORT_PROMPT.invoke(
            {"context": context}
        )

        response = self.llm.invoke(prompt)

        response_text = response.content.strip()

        if response_text.startswith("```"):
            response_text = response_text.replace("```json", "")
            response_text = response_text.replace("```", "")
            response_text = response_text.strip()
        try:

            report_dict = json.loads(response_text)

        except Exception as e:

            print(response_text)

            raise Exception(
                f"Invalid JSON returned by LLM: {e}"
            )

        report_dict = ReportNormalizer.normalize(
            report_dict
        )

        report_dict = ReportSchemaRepair.repair(
            report_dict
        )

        print("=" * 80)
        print(report_dict)
        print("=" * 80)

        return StartupReport.model_validate(
            report_dict
        )
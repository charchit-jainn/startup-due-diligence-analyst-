from typing import Any


class ReportNormalizer:

    @staticmethod
    def normalize(report: dict[str, Any]) -> dict[str, Any]:

        # --------------------------
        # String Fields
        # --------------------------

        string_fields = [
            "startup_name",
            "executive_summary",
            "business_model",
            "problem_statement",
            "solution",
            "target_market",
            "revenue_model",
            "team_assessment",
            "financial_analysis",
            "investment_recommendation",
        ]

        for field in string_fields:

            value = report.get(field)

            if value is None:

                report[field] = ""

            elif isinstance(value, list):

                report[field] = "\n".join(str(v) for v in value)

            else:

                report[field] = str(value)

        # --------------------------
        # List Fields
        # --------------------------

        list_fields = [
            "competitive_advantages",
            "risks",
        ]

        for field in list_fields:

            value = report.get(field)

            if value is None:

                report[field] = []

            elif isinstance(value, str):

                report[field] = [
                    item.strip()
                    for item in value.split(",")
                    if item.strip()
                ]

            elif not isinstance(value, list):

                report[field] = [str(value)]

        # --------------------------
        # SWOT
        # --------------------------

        swot = report.setdefault("swot", {})

        for key in [
            "strengths",
            "weaknesses",
            "opportunities",
            "threats",
        ]:

            value = swot.get(key)

            if value is None:

                swot[key] = []

            elif isinstance(value, str):

                swot[key] = [
                    item.strip()
                    for item in value.split(",")
                    if item.strip()
                ]

            elif not isinstance(value, list):

                swot[key] = [str(value)]

        # --------------------------
        # Investment Score
        # --------------------------

        score = report.setdefault("investment_score", {})

        aliases = {

            "competitive_advantages": "competitive_advantage",
            "competitive_strength": "competitive_advantage",
            "competition": "competitive_advantage",
            "competitiveScore": "competitive_advantage",

        }

        for old_key, new_key in aliases.items():

            if old_key in score and new_key not in score:

                score[new_key] = score.pop(old_key)

        numeric_fields = [

            "market_opportunity",
            "team_strength",
            "product_technology",
            "business_model",
            "financial_health",
            "scalability",
            "competitive_advantage",
            "execution_risk",
            "overall",

        ]

        for field in numeric_fields:

            value = score.get(field, 0)

            try:

                score[field] = float(value)

            except Exception:

                score[field] = 0.0

        # --------------------------
        # Confidence
        # --------------------------

        try:

            report["confidence_score"] = float(
                report.get(
                    "confidence_score",
                    0,
                )
            )

        except Exception:

            report["confidence_score"] = 0.0

        return report
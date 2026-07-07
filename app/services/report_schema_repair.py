from copy import deepcopy


DEFAULT_REPORT = {

    "startup_name": "",
    "executive_summary": "",
    "business_model": "",
    "problem_statement": "",
    "solution": "",
    "target_market": "",
    "revenue_model": "",
    "competitive_advantages": [],
    "team_assessment": "",
    "financial_analysis": "",
    "risks": [],

    "swot": {

        "strengths": [],
        "weaknesses": [],
        "opportunities": [],
        "threats": [],

    },

    "investment_recommendation": "",

    "confidence_score": 0.0,

    "investment_score": {

        "market_opportunity": 0.0,
        "team_strength": 0.0,
        "product_technology": 0.0,
        "business_model": 0.0,
        "financial_health": 0.0,
        "scalability": 0.0,
        "competitive_advantage": 0.0,
        "execution_risk": 0.0,
        "overall": 0.0,

    }

}


class ReportSchemaRepair:

    @staticmethod
    def repair(report: dict) -> dict:

        repaired = deepcopy(DEFAULT_REPORT)

        for key, value in report.items():

            if key != "swot" and key != "investment_score":

                repaired[key] = value

        if "swot" in report:

            repaired["swot"].update(report["swot"])

        if "investment_score" in report:

            repaired["investment_score"].update(
                report["investment_score"]
            )

        return repaired
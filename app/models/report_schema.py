from pydantic import BaseModel
from typing import List




class SWOT(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    opportunities: List[str]
    threats: List[str]


class InvestmentScore(BaseModel):
    market_opportunity: float
    team_strength: float
    product_technology: float
    business_model: float
    financial_health: float
    scalability: float
    competitive_advantage: float
    execution_risk: float
    overall: float


class StartupReport(BaseModel):
    startup_name: str

    executive_summary: str

    business_model: str

    problem_statement: str

    solution: str

    target_market: str

    revenue_model: str

    competitive_advantages: List[str]

    team_assessment: str

    financial_analysis: str

    risks: List[str]

    swot: SWOT

    investment_recommendation: str

    confidence_score: float

    investment_score: InvestmentScore
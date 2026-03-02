"""Pydantic models for structured extraction from earnings call transcripts."""

from __future__ import annotations
from enum import Enum
from pydantic import BaseModel, Field


class Sentiment(str, Enum):
    BULLISH = "bullish"
    BEARISH = "bearish"
    NEUTRAL = "neutral"


class FinancialMetric(BaseModel):
    """A single financial metric extracted from the transcript."""
    name: str = Field(description="Metric name, e.g. 'Revenue', 'EPS'")
    value: str = Field(description="Reported value including units")
    period: str = Field(description="Reporting period, e.g. 'Q3 2025'")
    yoy_change: str | None = Field(
        default=None,
        description="Year-over-year change if mentioned, e.g. '+12%'",
    )


class RiskFactor(BaseModel):
    """A risk or concern raised during the call."""
    category: str = Field(description="Risk category, e.g. 'Regulatory', 'Supply Chain'")
    description: str = Field(description="Brief description of the risk")
    severity: str = Field(description="low, medium, or high")


class GuidanceItem(BaseModel):
    """Forward-looking guidance provided by management."""
    metric: str = Field(description="What metric the guidance is for")
    outlook: str = Field(description="The forward guidance statement")


class EarningsReport(BaseModel):
    """Structured extraction from an earnings call transcript."""
    company: str = Field(description="Company name")
    ticker: str = Field(description="Stock ticker symbol")
    quarter: str = Field(description="Reporting quarter, e.g. 'Q3 2025'")
    overall_sentiment: Sentiment = Field(
        description="Overall sentiment of management's commentary"
    )
    key_metrics: list[FinancialMetric] = Field(
        description="Key financial metrics reported"
    )
    risks: list[RiskFactor] = Field(
        description="Risk factors and concerns mentioned"
    )
    guidance: list[GuidanceItem] = Field(
        description="Forward-looking guidance items"
    )
    summary: str = Field(
        description="2-3 sentence executive summary of the call"
    )

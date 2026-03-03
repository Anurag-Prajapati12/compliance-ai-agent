from pydantic import BaseModel, Field
from typing import Literal


class ComplianceAnswer(BaseModel):
    answer: str = Field(..., description="Final factual answer")
    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1"
    )
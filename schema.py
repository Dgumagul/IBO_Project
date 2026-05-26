from pydantic import BaseModel
from typing import Optional, List


class DiagnoseRequests(BaseModel):
    crop: str
    symptoms: str
    region: str
    language: str

class DiagnoseResponse(BaseModel):
    diagnosis: str
    confidence: str
    treatment: list[str]
    prevention: list[str]
    urgency: str

class ConsultRequests(BaseModel):
    question: str
    language: str


class ConsultResponse(BaseModel):
    answer: str
    tips: Optional[list[str]]





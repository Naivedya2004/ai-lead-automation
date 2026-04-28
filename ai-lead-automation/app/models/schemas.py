from pydantic import BaseModel, EmailStr, Field

class LeadInput(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    company: str
    message: str = ""

class EnrichResponse(BaseModel):
    linkedin_url: str
    company_size: str
    industry: str

class ClassifyInput(BaseModel):
    message: str

class ClassifyResponse(BaseModel):
    intent: str
    confidence: float
from pydantic import BaseModel, Field
from typing import Literal, Optional

LoanStatus = Literal["PENDING", "APPROVED", "REJECTED"]

class LoanCreate(BaseModel):
    applicant_name: str = Field(..., min_length=2, max_length=100)
    income: float = Field(..., gt=0)
    loan_amount: float = Field(..., gt=0)

class LoanResponse(BaseModel):
    id: int
    applicant_name: str
    income: float
    loan_amount: float
    status: LoanStatus

    class Config:
        from_attributes = True

class LoanListItem(BaseModel):
    id: int
    applicant_name: str
    loan_amount: float
    status: LoanStatus

    class Config:
        from_attributes = True

class ActionResponse(BaseModel):
    message: str
    status: LoanStatus
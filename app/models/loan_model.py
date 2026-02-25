from sqlalchemy import Column, Integer, String, Float
from app.core.db import Base

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)
    applicant_name = Column(String, nullable=False)
    income = Column(Float, nullable=False)
    loan_amount = Column(Float, nullable=False)
    status = Column(String, nullable=False, default="PENDING")  # PENDING/APPROVED/REJECTED
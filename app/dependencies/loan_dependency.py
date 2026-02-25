from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService

def get_loan_repository(db: Session = Depends(get_db)) -> LoanRepository:
    return LoanRepository(db)

def get_loan_service(repo: LoanRepository = Depends(get_loan_repository)) -> LoanService:
    return LoanService(repo)
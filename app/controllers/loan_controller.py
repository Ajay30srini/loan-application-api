from fastapi import APIRouter, Depends, status
from app.schemas.loan_schema import LoanCreate, LoanResponse, LoanListItem, ActionResponse
from app.services.loan_service import LoanService
from app.dependencies.loan_dependency import get_loan_service

router = APIRouter(prefix="/loans", tags=["Loans"])

@router.post("", response_model=LoanResponse, status_code=status.HTTP_201_CREATED)
def submit_loan(payload: LoanCreate, service: LoanService = Depends(get_loan_service)):
    loan = service.submit_application(payload)
    return loan

@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(loan_id: int, service: LoanService = Depends(get_loan_service)):
    return service.get_application(loan_id)

@router.get("", response_model=list[LoanListItem])
def list_loans(service: LoanService = Depends(get_loan_service)):
    return service.list_applications()

@router.put("/{loan_id}/approve", response_model=ActionResponse)
def approve_loan(loan_id: int, service: LoanService = Depends(get_loan_service)):
    loan = service.approve(loan_id)
    return {"message": "Loan approved successfully", "status": loan.status}

@router.put("/{loan_id}/reject", response_model=ActionResponse)
def reject_loan(loan_id: int, service: LoanService = Depends(get_loan_service)):
    loan = service.reject(loan_id)
    return {"message": "Loan rejected", "status": loan.status}
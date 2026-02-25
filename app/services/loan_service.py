from fastapi import HTTPException
from app.repositories.loan_repository import LoanRepository
from app.models.loan_model import LoanApplication
from app.schemas.loan_schema import LoanCreate

class LoanService:
    def __init__(self, repo: LoanRepository):
        self.repo = repo

    @staticmethod
    def _eligibility_limit(income: float) -> float:
        # PDF rule: max eligible loan = income * 10
        return income * 10

    def submit_application(self, payload: LoanCreate) -> LoanApplication:
        # Validate income details handled by Pydantic (gt=0)
        eligibility = self._eligibility_limit(payload.income)

        if payload.loan_amount > eligibility:
            # PDF says reject automatically if exceeds eligibility
            loan = LoanApplication(
                applicant_name=payload.applicant_name,
                income=payload.income,
                loan_amount=payload.loan_amount,
                status="REJECTED",
            )
            return self.repo.create(loan)

        loan = LoanApplication(
            applicant_name=payload.applicant_name,
            income=payload.income,
            loan_amount=payload.loan_amount,
            status="PENDING",
        )
        return self.repo.create(loan)

    def get_application(self, loan_id: int) -> LoanApplication:
        loan = self.repo.get_by_id(loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan application not found")
        return loan

    def list_applications(self) -> list[LoanApplication]:
        return self.repo.list_all()

    def approve(self, loan_id: int) -> LoanApplication:
        loan = self.get_application(loan_id)

        if loan.status != "PENDING":
            raise HTTPException(status_code=400, detail="Only pending loans can be approved")

        eligibility = self._eligibility_limit(loan.income)
        if loan.loan_amount > eligibility:
            raise HTTPException(status_code=400, detail="Loan amount exceeds eligibility limit")

        return self.repo.update_status(loan, "APPROVED")

    def reject(self, loan_id: int) -> LoanApplication:
        loan = self.get_application(loan_id)

        if loan.status != "PENDING":
            raise HTTPException(status_code=400, detail="Only pending loans can be rejected")

        return self.repo.update_status(loan, "REJECTED")
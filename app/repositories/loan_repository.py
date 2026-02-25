from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.loan_model import LoanApplication

class LoanRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loan: LoanApplication) -> LoanApplication:
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def get_by_id(self, loan_id: int) -> LoanApplication | None:
        stmt = select(LoanApplication).where(LoanApplication.id == loan_id)
        return self.db.execute(stmt).scalars().first()

    def list_all(self) -> list[LoanApplication]:
        stmt = select(LoanApplication).order_by(LoanApplication.id.desc())
        return list(self.db.execute(stmt).scalars().all())

    def update_status(self, loan: LoanApplication, new_status: str) -> LoanApplication:
        loan.status = new_status
        self.db.commit()
        self.db.refresh(loan)
        return loan
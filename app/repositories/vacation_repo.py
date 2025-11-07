from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import date


from app.models.vacation import Vacation
from app.schemas.vacation import VacationCreate

def create_vacation(db: Session, vacation_in: VacationCreate) -> Vacation:
    try:
        vacation = Vacation(**vacation_in.model_dump())
        db.add(vacation)
        db.commit()
        db.refresh(vacation)
        return vacation
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not create vacation")

def get_vacation_for_month(db: Session, employee_id: int, year_month: date):
    return db.query(Vacation).filter_by(employee_id=employee_id, year_month=year_month).first()
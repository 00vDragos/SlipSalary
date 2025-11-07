from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.schemas.vacation import VacationCreate
from app.repositories.vacation_repo import get_vacation_for_month,create_vacation



def add_vacation(db: Session, vacation_in: VacationCreate):
    existing = get_vacation_for_month(db, vacation_in.employee_id, vacation_in.year_month)
    if existing:
        raise HTTPException(status_code=400, detail="Vacation already exists for this employee and month.")
    return create_vacation(db, vacation_in)
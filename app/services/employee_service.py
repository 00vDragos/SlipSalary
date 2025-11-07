from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.schemas.employee import EmployeeCreate
from app.repositories.employee_repo import create_employee

def add_employee(db: Session, employee_in: EmployeeCreate):
    try:
        return create_employee(db, employee_in)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to add employee: {str(e)}")

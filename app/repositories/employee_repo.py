from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate

def create_employee(db: Session, employee_in: EmployeeCreate) -> Employee:
    try:
        employee = Employee(**employee_in.model_dump())
        db.add(employee)
        db.commit()
        db.refresh(employee)
        return employee
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to add employee: {str(e)}")


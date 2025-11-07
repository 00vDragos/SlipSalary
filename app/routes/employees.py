from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import SessionLocal, get_db
from app.models.employee import Employee
from app.schemas.employee import EmployeeOut, EmployeeCreate
from app.services.employee_service import add_employee

router = APIRouter()



@router.post("/employee", response_model=EmployeeOut)
def create_employee_endpoint(
    employee_in: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return add_employee(db, employee_in)



@router.get("/employees", response_model=List[EmployeeOut])
def get_all_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    print(" Employees fetched:", employees)
    return employees


@router.get("/manager/team", response_model=List[EmployeeOut])
def get_manager_team(manager_id: int, db: Session = Depends(get_db)):
    employees = db.query(Employee).filter(Employee.manager_id == manager_id).all()

    if not employees:
        raise HTTPException(status_code=404, detail=f"No employees found for manager_id={manager_id}")

    return employees

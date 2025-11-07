#Logica aplicatiei
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories.salary_repo import (create_salary,get_salary_for_month)
from app.schemas.salary import SalaryCreate

def add_salary(db: Session, salary_in: SalaryCreate):
    # verificăm dacă deja există un salariu în acea lună
    existing = get_salary_for_month(
        db,
        employee_id=salary_in.employee_id,
        year_month=salary_in.year_month
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Salary already exists for this employee and month."
        )

    return create_salary(db, salary_in)

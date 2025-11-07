# Doar interactiuni cu DB
#Repository-ul nu conține logică de decizie, doar face efectiv insertul
from datetime import date
from sqlalchemy.orm import Session
from app. models.salary import Salary
from app.schemas.salary import SalaryCreate

def create_salary(db: Session, salary_in: SalaryCreate) -> Salary:
    salary= Salary(**salary_in.model_dump()) #DESTRUCTURARE de dictionar
    db.add(salary),
    db.commit(),
    db.refresh(salary)
    return salary

def get_salary_for_month(db: Session, employee_id: int, year_month: date):
    return db.query(Salary).filter(
        Salary.employee_id == employee_id,
        Salary.year_month == year_month
    ).first()

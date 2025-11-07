from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.services.salary_service import add_salary
from app.db.session import SessionLocal, get_db
from app.models.salary import Salary
from app.schemas.salary import SalaryCreate

router = APIRouter()

"""Aici doar preluam inputul, apelam serviciul si returnam raspunsul
   fata de ce s-a folosit in primul proiect unde toata logica era in routes
   si facea codul mai greu de testat/citit/reutilizat in functionalitati diferite"""

@router.post("/salary")
def create_salary_endpoint(
        salary_in: SalaryCreate,
        db: Session = Depends(get_db)
):
    return add_salary(db,salary_in)


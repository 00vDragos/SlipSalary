from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.schemas.vacation import VacationCreate, VacationOut
from app.services.vacation_service import add_vacation
from app.db.session import get_db
from app.models.vacation import Vacation

router = APIRouter()

@router.post("/vacation", response_model=VacationOut)
def create_vacation_endpoint(vacation_in: VacationCreate, db: Session = Depends(get_db)):
    return add_vacation(db, vacation_in)
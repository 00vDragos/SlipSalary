from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.bonus import BonusCreate, BonusOut
from app.services.bonus_service import add_bonus, get_all_bonuses

router = APIRouter()

@router.post("/bonus")
def create_bonus(bonus_in: BonusCreate, db: Session = Depends(get_db)):
    return add_bonus(db, bonus_in)

@router.get("/bonus", response_model=list[BonusOut])
def read_all_bonuses(db: Session = Depends(get_db)):
    return get_all_bonuses(db)

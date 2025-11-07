from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repositories.bonus_repo import create_bonus, get_bonus_for_month, get_all_bonuses as repo_get_all_bonuses
from app.schemas.bonus import BonusCreate

def add_bonus(db: Session, bonus_in: BonusCreate):
    existing= get_bonus_for_month(
        db,
        employee_id=bonus_in.employee_id,
        year_month=bonus_in.year_month
    )
    if existing:
        raise HTTPException(status_code=400, detail="Bonus already exists")
    return create_bonus(db, bonus_in)

def get_all_bonuses(db: Session):
    return repo_get_all_bonuses(db)

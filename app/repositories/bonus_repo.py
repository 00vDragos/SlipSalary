from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import HTTPException
from datetime import date

from app.models.bonus import Bonus
from app.schemas.bonus import BonusCreate


def create_bonus(db: Session, bonus_in:BonusCreate) -> Bonus:
    try:
        bonus = Bonus(**bonus_in.model_dump())
        db.add(bonus)
        db.commit()
        db.refresh(bonus)
        return bonus
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Invalid id or bonus already exists")
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f" Database error: {str(e)}")

def get_bonus_for_month(db: Session, employee_id: int, year_month: date):
    try:
        return db.query(Bonus).filter(
            Bonus.employee_id == employee_id,
            Bonus.year_month == year_month
        ).first()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f" Database error: {str(e)}")

def get_all_bonuses(db: Session):
    try:
        return db.query(Bonus).all()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f" Could not fetch bonuses: {str(e)}")

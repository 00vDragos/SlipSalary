from sqlalchemy import Column, Integer, ForeignKey, Date, Float
from sqlalchemy.orm import relationship

from app.db.base import Base

class Bonus(Base):
    __tablename__ = 'bonuses'

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    year_month = Column(Date, nullable=False)
    amount = Column(Float, nullable=False)


    
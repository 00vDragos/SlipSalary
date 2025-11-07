from sqlalchemy import Column, String, Integer, ForeignKey,Date
from sqlalchemy.orm import relationship
from app.db.base import Base

class Vacation(Base):
    __tablename__ = 'vacation_days'
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey('employees.id'),nullable=False)
    year_month = Column(Date ,nullable=False)
    days = Column(Integer,nullable=False)
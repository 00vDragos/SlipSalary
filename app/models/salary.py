from sqlalchemy import Column, Integer, String, ForeignKey, Float, Date
from sqlalchemy.orm import relationship
from app.db.base import Base

class Salary(Base):
    __tablename__ = 'salaries'

    id = Column(Integer, primary_key=True,index=True)
    employee_id = Column(Integer, ForeignKey('employees.id'),nullable=False)
    year_month = Column(Date, nullable=False)
    amount = Column(Float,nullable=False)

    employee=relationship("Employee",backref="salaries")

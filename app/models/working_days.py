from sqlalchemy import Column, String, Integer, ForeignKey, Date
from sqlalchemy.orm import relationship

from app.db.base import Base

class WorkingDays(Base):
    __tablename__ = "working_days"

    id = Column(Integer, primary_key=True,index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    year_month = Column(Date,nullable=False)
    days = Column(Integer,nullable=False)

    employee = relationship("Employee",backref="working_days")

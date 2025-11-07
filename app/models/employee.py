from sqlalchemy import Column, String, Integer, ForeignKey, Enum
from sqlalchemy.orm import relationship

from app.db.base import Base
import enum

#Definim tabela employees care include angajatii simpli cat si managerii

class RoleEnum(enum.Enum):
    employee = "employee"
    manager = "manager"

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String,unique=False, nullable=False)
    cnp= Column(String,unique=True, nullable=False)
    role=Column(Enum(RoleEnum),nullable=False)

    manager_id= Column(Integer, ForeignKey("employees.id"), nullable=True)

    #Relatia de self referinta
    manager = relationship("Employee", remote_side=[id],backref="team_manager")

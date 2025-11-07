from pydantic import BaseModel, EmailStr, Field
from typing import Optional

from app.models.employee import RoleEnum

class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    cnp:str
    role: RoleEnum
    manager_id:Optional[int]= None

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "first_name": "Andrei",
                    "last_name": "Popescu",
                    "email": "andrei.popescu@example.com",
                    "cnp": "1990501020011",
                    "role": "employee",
                    "manager_id": 1
                }
            ]
        }
    }


class EmployeeOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    cnp: str
    role: RoleEnum
    manager_id: int | None

    class Config:
        from_attributes = True
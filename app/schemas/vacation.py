from pydantic import BaseModel, Field
from datetime import date

from pydantic import BaseModel
from datetime import date

class VacationCreate(BaseModel):
    employee_id: int
    year_month: date
    days: int

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "employee_id": 2,
                    "year_month": "2025-10-01",
                    "days": 5
                }
            ]
        }
    }

class VacationOut(BaseModel):
    id: int
    employee_id: int
    year_month: date
    days: int

    model_config = {
        "from_attributes": True
    }
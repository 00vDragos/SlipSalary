from pydantic import BaseModel, Field

from datetime import date


class BonusCreate(BaseModel):
    employee_id: int
    year_month: date
    amount: float

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "employee_id": 2,
                    "year_month": "2025-10-01",
                    "amount": 1000.0
                }
            ]
        }
    }

class BonusOut(BaseModel):
    id:int
    employee_id: int
    year_month: date
    amount: float

    model_config ={
        "from_attributes":True
    }

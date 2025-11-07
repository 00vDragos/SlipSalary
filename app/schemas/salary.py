from pydantic import BaseModel
from datetime import date

# reprezinta payload-ul pe care il primeste api-ul
class SalaryCreate(BaseModel):
    employee_id: int
    year_month: date
    amount: float

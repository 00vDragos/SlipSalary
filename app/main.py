from fastapi import FastAPI
from app.routes import employees, salary, bonus,vacation, aggregator



app = FastAPI()

app.include_router(employees.router)
app.include_router(salary.router)
app.include_router(bonus.router)
app.include_router(vacation.router)
app.include_router(aggregator.router)




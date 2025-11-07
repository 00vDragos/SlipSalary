import traceback
from fastapi import APIRouter, Depends, Query, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from datetime import date

from app.services.aggregator_service import create_csv
from app.db.session import get_db
from app.utils.email_utils import send_email_with_attachment
from app.models.employee import Employee
from app.services.pdf_service import send_pdf_to_employee

router = APIRouter()

@router.get("/manager/report", response_class=FileResponse)
def generate_manager_csv(
    manager_id: int = Query(..., description="ID-ul managerului"),
    target_month: date = Query(..., description="Luna în format YYYY-MM-DD"),
    db: Session = Depends(get_db)
):
    try:
        file_path = create_csv(db, manager_id, target_month)
        return FileResponse(path=file_path, filename=file_path.split("/")[-1], media_type='text/csv')
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Eroare la generarea fișierului: {str(e)}")

from app.utils.email_utils import send_email_with_attachment

@router.post("/sendAggregatedEmployeeData")
def send_csv_report(
    manager_id: int = 1,
    month: date = date.today(),
    db: Session = Depends(get_db)
):
    file_path = create_csv(db, manager_id, month)

    manager = db.query(Employee).filter(Employee.id == manager_id).first()
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")

    send_email_with_attachment(
        to_email=manager.email,
        subject="Raport salarial lunar (CSV)",
        body=f"Bună {manager.first_name},\n\nAtașat este raportul salarial pentru luna {month.strftime('%Y-%m')}.",
        attachment_path=file_path
    )

    return {"message": f"Email trimis către {manager.email}"}


@router.post("/sendPayslipsToEmployee")
def send_payslips_endpoint(
    manager_id: int = 1,
    month: date = date.today(),
    db: Session = Depends(get_db)
):
    try:
        send_pdf_to_employee(db, manager_id, month)
        return {"message": f"Payslips sent to employees of manager ID {manager_id} for month {month.strftime('%Y-%m')}."}
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


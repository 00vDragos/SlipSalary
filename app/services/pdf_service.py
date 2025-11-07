from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import os
from PyPDF2 import PdfReader, PdfWriter
from sqlalchemy.orm import Session
from datetime import date

from app.utils.email_utils import send_email_with_attachment
from app.models.employee import Employee
from app.models.salary import Salary
from app.models.bonus import Bonus
from app.models.vacation import Vacation


def generate_pdf(employee, salary, vacation, bonus, month) -> str:
    file_dir = "app/files"
    os.makedirs(file_dir, exist_ok=True)
    raw_pdf_path = os.path.join(file_dir, f"salary_slip_{employee.id}_{month.strftime('%Y-%m')}_raw.pdf")
    final_pdf_path = os.path.join(file_dir, f"salary_slip_{employee.id}_{month.strftime('%Y-%m')}.pdf")

    # Generăm PDF-ul
    c = canvas.Canvas(raw_pdf_path, pagesize=A4)
    c.setFont("Helvetica", 12)
    c.drawString(100, 800, f"Salary Slip - {month.strftime('%B %Y')}")
    c.drawString(100, 770, f"Name: {employee.first_name} {employee.last_name}")
    c.drawString(100, 750, f"Email: {employee.email}")
    c.drawString(100, 730, f"CNP: {employee.cnp}")
    c.drawString(100, 710, f"Role: {employee.role.value}")
    c.drawString(100, 690, f"Salary: {salary.amount if salary else 0.0}")
    c.drawString(100, 670, f"Vacation Days: {vacation.days if vacation else 0}")
    c.drawString(100, 650, f"Bonus: {bonus.amount if bonus else 0.0}")
    c.save()

    # Protejăm PDF-ul cu parolă (CNP-ul angajatului)
    reader = PdfReader(raw_pdf_path)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt(user_password=employee.cnp)

    with open(final_pdf_path, "wb") as f:
        writer.write(f)

    # Ștergem versiunea neprotejată
    os.remove(raw_pdf_path)

    return final_pdf_path

def send_pdf_to_employee(db: Session, manager_id: int, target_month: date):
    employees = db.query(Employee).filter(Employee.manager_id == manager_id).all()
    if not employees:
        raise ValueError(f"No employees found for manager with id {manager_id}")

    for emp in employees:
        salary = db.query(Salary).filter(Salary.employee_id == emp.id, Salary.year_month == target_month).first()
        bonus = db.query(Bonus).filter(Bonus.employee_id == emp.id, Bonus.year_month == target_month).first()
        vacation = db.query(Vacation).filter(Vacation.employee_id == emp.id,Vacation.year_month == target_month).first()

        pdf_path = generate_pdf(emp, salary, vacation, bonus, target_month)

        try:
            send_email_with_attachment(
                to_email=emp.email,
                subject=f"Fluturaș salariu - {month.strftime('%B %Y')}",
                body="Documentul PDF este parolat cu CNP-ul tău.",
                attachment_path=pdf_path
            )
        except Exception as e:
            print(f"[Eroare] Nu s-a putut trimite PDF-ul către {emp.email}: {e}")
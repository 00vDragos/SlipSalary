import csv,os,smtplib,ssl
from datetime import date
from sqlalchemy.orm import Session
from email.message import EmailMessage

from app.models.employee import Employee
from app.models.salary import Salary
from app.models.vacation import Vacation
from app.models.bonus import Bonus
from app.utils.email_utils import send_email_with_attachment

def create_csv(db: Session, manager_id: int, target_month: date) -> str:
    employees = db.query(Employee).filter(Employee.manager_id == manager_id).all()

    if not employees:
        raise ValueError(f"No employees found for manager with id {manager_id}")

    file_dir = "app/files"
    os.makedirs(file_dir, exist_ok=True)
    file_path = os.path.join(file_dir, f"payroll_report_manager_{manager_id}_{target_month.strftime('%Y-%m')}.csv")

    with open(file_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([
            "Employee Name",
            "Salary",
            "Vacation Days",
            "Working Days",
            "Bonus"
        ])

        for emp in employees:
            # Salary for month
            salary = db.query(Salary).filter(
                Salary.employee_id == emp.id,
                Salary.year_month == target_month
            ).first()
            salary_amount = salary.amount if salary else 0.0

            # Vacation days
            vacation_days = db.query(Vacation).filter(
                Vacation.employee_id == emp.id,
                Vacation.year_month == target_month
            ).first()
            vac_days = vacation_days.days if vacation_days else 0

            # Bonus
            bonus = db.query(Bonus).filter(
                Bonus.employee_id == emp.id,
                Bonus.year_month == target_month
            ).first()
            bonus_amount = bonus.amount if bonus else 0.0

            # Working days = 21 - vacation_days
            working_days = 21 - vac_days

            writer.writerow([
                f"{emp.first_name} {emp.last_name}",
                salary_amount,
                vac_days,
                working_days,
                bonus_amount
            ])


    return file_path

def send_csv_to_manager(manager_email: str, csv_path: str, smtp_user: str, smtp_password: str):
    msg = EmailMessage()
    msg["Subject"] = "Salary Report CSV"
    msg["From"] = smtp_user
    msg["To"] = manager_email
    msg.set_content("Attached is the salary report CSV for your team.")

    # Citim fișierul și îl atașăm
    with open(csv_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(csv_path)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    # Trimitem emailul
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
        smtp.login(smtp_user, smtp_password)
        smtp.send_message(msg)


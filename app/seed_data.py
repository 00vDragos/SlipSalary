from app.db.session import SessionLocal
from app.models.employee import Employee, RoleEnum
from datetime import datetime

db = SessionLocal()

# Verificăm dacă datele există deja
existing = db.query(Employee).first()
if existing:
    print("Datele de test există deja.")
    db.close()
    exit()

# Cream managerul
manager = Employee(
    first_name="Ana",
    last_name="Popescu",
    email="ana.manager@endava.com",
    cnp="1234567890123",
    role=RoleEnum.manager
)

# Cream angajați care aparțin de Ana
employee1 = Employee(
    first_name="Radu",
    last_name="Ionescu",
    email="radu.ionescu@endava.com",
    cnp="2234567890123",
    role=RoleEnum.employee,
    manager=manager
)

employee2 = Employee(
    first_name="Ioana",
    last_name="Marin",
    email="ioana.marin@endava.com",
    cnp="3234567890123",
    role=RoleEnum.employee,
    manager=manager
)

db.add_all([manager, employee1, employee2])
db.commit()
print("✅ Datele de test au fost inserate.")
db.close()

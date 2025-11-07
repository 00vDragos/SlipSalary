# 🧾 SlipSalary App

SlipSalary este o aplicație backend scrisă în **FastAPI** care permite gestionarea salariilor angajaților, generarea de rapoarte în format CSV pentru manageri și trimiterea fluturașilor de salariu (PDF parolat) către angajați prin email.


---

## Descriere generală

Aplicația oferă următoarele funcționalități:
- adăugare angajați (employee / manager)
- înregistrare salarii, bonusuri, zile de concediu
- generare raport CSV pentru manageri
- generare PDF parolat pentru angajați
- trimiterea automată a acestor fișiere prin email

---

## Funcționalități principale

- [x] `POST /employee` – Adaugă un angajat/manager
- [x] `POST /salary`, `POST /bonus`, `POST /vacation` – Înregistrează valori lunare
- [x] `GET /manager/report?manager_id=1&target_month=2025-11-01` – Generează CSV pentru un manager
- [x] `POST /sendAggregatedEmployeeData` – Trimite raportul CSV prin email managerului
- [x] `POST /sendPayslipsToEmployee` – Trimite fluturașii PDF (cu parolă) angajaților din echipa managerului
- [x] PDF-urile sunt parolate cu CNP-ul angajatului
- [x] Format CSV cu nume angajat, salariu, zile concediu, bonus, zile lucrate
- [x] Arhitectură modulară: **routers** / **services** / **repositories** / **schemas** / **models**

---

## Tehnologii utilizate

- **FastAPI** – framework principal
- **Pydantic v2** – validare și serializare date
- **SQLAlchemy v2** – ORM
- **PostgreSQL 15** – bază de date
- **Docker & Docker Compose**
- **ReportLab + PyPDF2** – generare și criptare PDF
- **smtplib + email.message** – trimitere email cu atașament
- **.env** – gestionare variabile de mediu

---

## Structura proiectului

```
app/
├── db/
│   └── session.py
├── models/
│   ├── employee.py
│   ├── salary.py
│   ├── bonus.py
│   └── vacation.py
├── schemas/
├── services/
├── repositories/
├── routes/
├── utils/
│   └── email_utils.py
├── files/
│   └── (csv/pdf generate)
├── main.py
.env
docker-compose.yml
```

---

##Setup local (cu Docker)

1. Asigură-te că ai instalat:
   - Python 3.11+
   - Docker și Docker Compose

2. Creează fișierul `.env`:

```
EMAIL_FROM=exemplu@gmail.com
EMAIL_USER=exemplu@gmail.com
EMAIL_PASS=parola_app_specifica
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
```

3. Rulează aplicația:

```bash
docker compose up --build
```

4. Accesează:
```
http://localhost:8000/docs
```

---

## Variabile de mediu necesare

| Variabilă       | Descriere                            |
|------------------|----------------------------------------|
| `EMAIL_FROM`     | Adresa Gmail de la care se trimit mailuri |
| `EMAIL_USER`     | Utilizator pentru SMTP (Gmail)        |
| `EMAIL_PASS`     | Parolă aplicație (Google App Password) |
| `EMAIL_HOST`     | `smtp.gmail.com`                      |
| `EMAIL_PORT`     | `587`                                 |

---

## Exemple de request JSON

### POST /employee

```json
{
  "first_name": "Andrei",
  "last_name": "Popescu",
  "email": "andrei.popescu@example.com",
  "cnp": "1990501020011",
  "role": "employee",
  "manager_id": 1
}
```

### POST /salary

```json
{
  "employee_id": 2,
  "year_month": "2025-11-01",
  "amount": 7200
}
```

---

## TODO

- [ ] Validare suplimentară: prevenirea duplicării salariilor în aceeași lună
- [ ] Interfață web pentru manageri
- [ ] Logging centralizat și salvare pe fișier
- [ ] Teste automate (unit + integration)
- [ ] Arhivare PDF-uri după trimitere
- [ ] UI pentru generare rapoarte manuală

---

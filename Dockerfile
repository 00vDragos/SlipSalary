    #Dockerfile
FROM python:3.11-slim
    #Directorul de lucru
WORKDIR /app

# permite sa rulezi din terminal oricand python app/init_db.p fara sa fie erori de impot
ENV PYTHONPATH="${PYTHONPATH}:/app"

    # Copiem in container fisierele
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
    # Documenteaza portul de pe care va rula aplicatia (8000 FASTAPI default)
EXPOSE 8000
    # Comanda de rulare a imaginei doker
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


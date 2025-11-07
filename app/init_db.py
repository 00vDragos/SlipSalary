from app.db.base import Base
from app.db.session import engine

import app.models

def init_db():
    print("Creăm tabelele în baza de date...")
    Base.metadata.create_all(bind=engine)
    print(" Tabelele au fost create cu succes.")
if __name__ == '__main__':
    init_db()
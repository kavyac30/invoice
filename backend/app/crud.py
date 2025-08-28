# from . import models, database
# from sqlalchemy.orm import Session
# from fastapi import Depends

# def get_db():
#     db = database.SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# def get_passengers():
#     db = database.SessionLocal()
#     return db.query(models.Passenger).all()

# def get_passenger(pid):
#     db = database.SessionLocal()
#     return db.query(models.Passenger).filter(models.Passenger.id == pid).first()

# def update_download_status(pid, status):
#     db = database.SessionLocal()
#     p = db.query(models.Passenger).get(pid)
#     p.download_status = status
#     db.commit()

# def update_parse_status(pid, status):
#     db = database.SessionLocal()
#     p = db.query(models.Passenger).get(pid)
#     p.parse_status = status
#     db.commit()

# def save_invoice(pid, data):
#     db = database.SessionLocal()
#     invoice = models.Invoice(passenger_id=pid, **data)
#     p = db.query(models.Passenger).get(pid)
#     p.parse_status = "Success"
#     db.add(invoice)
#     db.commit()

# def get_invoices():
#     db = database.SessionLocal()
#     return db.query(models.Invoice).all()

# def get_summary():
#     db = database.SessionLocal()
#     rows = db.query(models.Invoice.airline, models.Invoice.amount).all()
#     summary = {}
#     for airline, amount in rows:
#         if airline:
#             summary[airline] = summary.get(airline, 0) + amount
#     return summary

# def get_high_value(threshold):
#     db = database.SessionLocal()
#     return db.query(models.Invoice).filter(models.Invoice.amount >= threshold).all()



from . import models, database
from sqlalchemy.orm import Session

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_passenger(db: Session, name: str):
    passenger = db.query(models.Passenger).filter_by(name=name).first()
    if passenger:
        return passenger
    passenger = models.Passenger(name=name, download_status="Success", parse_status="Pending")
    db.add(passenger)
    db.commit()
    db.refresh(passenger)
    return passenger

def create_invoice(db: Session, passenger_id: int, data: dict, raw_file: str):
    invoice = models.Invoice(passenger_id=passenger_id, raw_file=raw_file, **data)
    db.add(invoice)
    passenger = db.query(models.Passenger).get(passenger_id)
    passenger.parse_status = "Success"
    db.commit()
    db.refresh(invoice)
    return invoice

def get_passengers(db: Session):
    return db.query(models.Passenger).all()

def get_invoices(db: Session):
    return db.query(models.Invoice).all()

def get_summary(db: Session):
    rows = db.query(models.Invoice.airline, models.Invoice.amount).all()
    summary = {}
    for airline, amount in rows:
        if airline:
            summary[airline] = summary.get(airline, 0) + amount
    return summary

def get_high_value(db: Session, threshold: float):
    return db.query(models.Invoice).filter(models.Invoice.amount >= threshold).all()

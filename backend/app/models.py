# from sqlalchemy import Column, Integer, String, Float, ForeignKey
# from sqlalchemy.orm import relationship
# from .database import Base

# class Passenger(Base):
#     __tablename__ = "passengers"
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String)
#     invoice_id = Column(String, unique=True, nullable=True)
#     download_status = Column(String, default="Pending")
#     parse_status = Column(String, default="Pending")
#     invoice = relationship("Invoice", back_populates="passenger", uselist=False)

# class Invoice(Base):
#     __tablename__ = "invoices"
#     id = Column(Integer, primary_key=True, index=True)
#     passenger_id = Column(Integer, ForeignKey("passengers.id"))
#     invoice_no = Column(String)
#     date = Column(String)
#     airline = Column(String)
#     amount = Column(Float)
#     gstin = Column(String)
#     raw_file = Column(String)
#     passenger = relationship("Passenger", back_populates="invoice")


from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Passenger(Base):
    __tablename__ = "passengers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    download_status = Column(String, default="Pending")
    parse_status = Column(String, default="Pending")
    invoice = relationship("Invoice", back_populates="passenger", uselist=False)

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    passenger_id = Column(Integer, ForeignKey("passengers.id"))
    invoice_no = Column(String)
    date = Column(String)
    airline = Column(String)
    amount = Column(Float)
    gstin = Column(String)
    raw_file = Column(String)
    passenger = relationship("Passenger", back_populates="invoice")


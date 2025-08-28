from pydantic import BaseModel
from typing import Optional

class PassengerOut(BaseModel):
    id: int
    name: str
    invoice_id: Optional[str]
    download_status: str
    parse_status: str
    class Config: orm_mode = True

class InvoiceOut(BaseModel):
    id: int
    invoice_no: Optional[str]
    date: Optional[str]
    airline: Optional[str]
    amount: Optional[float]
    gstin: Optional[str]
    raw_file: str
    passenger_id: int
    class Config: orm_mode = True

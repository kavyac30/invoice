# from fastapi import FastAPI, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from app import database, crud, pdf_parser, models, schemas
# from pathlib import Path

# app = FastAPI(title="Invoice Parser API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # frontend allowed
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# models.Base.metadata.create_all(bind=database.engine)

# PDF_DIR = Path("backend/pdfs")

# @app.get("/passengers", response_model=list[schemas.PassengerOut])
# def get_passengers():
#     return crud.get_passengers()

# @app.post("/download/{pid}")
# def download_invoice(pid: int):
#     passenger = crud.get_passenger(pid)
#     if not passenger:
#         raise HTTPException(404, "Passenger not found")

#     pdf_file = PDF_DIR / f"{passenger.invoice_id}.pdf"
#     if not pdf_file.exists():
#         crud.update_download_status(pid, "Not Found")
#         return {"status": "Not Found"}

#     crud.update_download_status(pid, "Success")
#     return {"status": "Success", "file": str(pdf_file)}

# @app.post("/parse/{pid}")
# def parse_invoice(pid: int):
#     passenger = crud.get_passenger(pid)
#     if not passenger or passenger.download_status != "Success":
#         raise HTTPException(400, "Invoice not downloaded")

#     pdf_file = PDF_DIR / f"{passenger.invoice_id}.pdf"
#     if not pdf_file.exists():
#         crud.update_parse_status(pid, "Error")
#         return {"status": "Error"}

#     parsed = pdf_parser.parse_pdf(pdf_file)
#     crud.save_invoice(pid, parsed)
#     return {"status": "Success", "parsed": parsed}

# @app.get("/invoices", response_model=list[schemas.InvoiceOut])
# def get_invoices():
#     return crud.get_invoices()

# @app.get("/summary")
# def get_summary():
#     return crud.get_summary()

# @app.get("/highvalue/{threshold}")
# def get_high_value(threshold: float):
#     return crud.get_high_value(threshold)



from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
from sqlalchemy.orm import Session
from . import crud, database, pdf_parser

# Create tables
database.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

PDF_FOLDER = pdf_parser.PDF_FOLDER

@app.on_event("startup")
def load_pdfs():
    db = database.SessionLocal()
    try:
        all_data = pdf_parser.parse_all_pdfs()
        for data in all_data:
            name = Path(data["file_name"]).stem
            passenger = crud.create_passenger(db, name)
            crud.create_invoice(db, passenger.id, data, data["file_name"])
    finally:
        db.close()

@app.get("/passengers")
def read_passengers(db: Session = Depends(crud.get_db)):
    return crud.get_passengers(db)

@app.get("/invoices")
def read_invoices(db: Session = Depends(crud.get_db)):
    return crud.get_invoices(db)

@app.get("/invoices/{filename}")
def get_pdf(filename: str):
    file_path = PDF_FOLDER / filename
    if not file_path.exists():
        raise HTTPException(404, "PDF not found")
    return FileResponse(file_path)

@app.get("/summary")
def summary(db: Session = Depends(crud.get_db)):
    return crud.get_summary(db)

@app.get("/high_value/{threshold}")
def high_value(threshold: float, db: Session = Depends(crud.get_db)):
    return crud.get_high_value(db, threshold)


# import os
# from pathlib import Path
# from app import crud, models, database



# PDF_DIR = Path("backend/pdfs")

# def init_passengers():
#     if not PDF_DIR.exists():
#         print(f"PDF folder not found: {PDF_DIR.resolve()}")
#         return
    
#     db = database.SessionLocal()

#     for pdf_file in PDF_DIR.glob("*.pdf"):
#         invoice_id = pdf_file.stem  # filename without .pdf

#         # check if already exists
#         existing = db.query(models.Passenger).filter_by(invoice_id=invoice_id).first()
#         if existing:
#             continue

#         passenger = models.Passenger(
#             name="Passenger", 
#             invoice_id=invoice_id, 
#             download_status="Success", 
#             parse_status="Pending"
#         )
#         db.add(passenger)
#         db.commit()

#         print(f" Added passenger for invoice {invoice_id}")

#     db.close()
#     print(" Initialization complete!")

# if __name__ == "__main__":
#     init_passengers()


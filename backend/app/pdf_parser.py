# import pdfplumber, re

# def parse_pdf(pdf_path):
#     text = ""
#     with pdfplumber.open(pdf_path) as pdf:
#         for page in pdf.pages:
#             text += page.extract_text() or ""

#     result = {
#         "invoice_no": None,
#         "date": None,
#         "airline": None,
#         "amount": None,
#         "gstin": None,
#         "raw_file": str(pdf_path)
#     }

#     if m := re.search(r"Invoice\s*No[:\s]*([A-Z0-9-]+)", text, re.I):
#         result["invoice_no"] = m.group(1)

#     if m := re.search(r"(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})", text):
#         result["date"] = m.group(1)

#     if m := re.search(r"(?:Total|Amount)[:\s₹]*([0-9,]+\.?[0-9]*)", text, re.I):
#         result["amount"] = float(m.group(1).replace(",", ""))

#     if m := re.search(r"[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[A-Z0-9]{3}", text):
#         result["gstin"] = m.group(0)

#     for airline in ["IndiGo", "Air India", "SpiceJet", "Vistara", "GoAir", "AirAsia"]:
#         if airline.lower() in text.lower():
#             result["airline"] = airline
#             break

#     return result


import re
from pathlib import Path
from PyPDF2 import PdfReader

# Change this path to your local PDF folder
PDF_FOLDER = Path(r"C:\Users\Kavya\Desktop\hackathon\backend\app\pdfs")  

def parse_pdf(file_path: Path):
    reader = PdfReader(str(file_path))
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"

    invoice_no = re.search(r"Invoice No[:\s]*(\S+)", text)
    date = re.search(r"Date[:\s]*(\S+)", text)
    airline = re.search(r"Airline[:\s]*(.+)", text)
    amount = re.search(r"Amount[:\s]*([\d,.]+)", text)
    gstin = re.search(r"GSTIN[:\s]*(\S+)", text)

    return {
        "invoice_no": invoice_no.group(1) if invoice_no else None,
        "date": date.group(1) if date else None,
        "airline": airline.group(1).strip() if airline else None,
        "amount": float(amount.group(1).replace(",", "")) if amount else None,
        "gstin": gstin.group(1) if gstin else None,
        "file_name": file_path.name
    }

def parse_all_pdfs():
    results = []
    for pdf_file in PDF_FOLDER.glob("*.pdf"):
        data = parse_pdf(pdf_file)
        results.append(data)
    return results


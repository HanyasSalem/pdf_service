# libraries
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field
from fpdf import FPDF

import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ.get("API_KEY", "").strip()

app = FastAPI(title="PDF Generator Service")

class Doc(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1, max_length=20000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/generate")
def generate(doc: Doc, x_api_key: str = Header(None)):
    if not API_KEY or not x_api_key or x_api_key.strip() != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, doc.title, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 7, doc.text)

    return Response(
        content=bytes(pdf.output()),
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="document.pdf"'},
    )
from fastapi import FastAPI, UploadFile, File
import shutil
import os

from app.rag.generator import generate_answer
from app.ingestion.pipeline import ingest_pdfs

app = FastAPI(title="Multi Document Research Assistant")


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    save_path = f"data/raw_pdfs/{file.filename}"

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message": "File uploaded successfully"}


@app.post("/process")
def process_documents():

    ingest_pdfs()

    return {"message": "Documents processed successfully"}


@app.get("/ask")
def ask_question(question: str):

    answer = generate_answer(question)

    return {"answer": answer}
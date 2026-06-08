from fastapi import FastAPI
from pydantic import BaseModel

from app.db.database import engine
from app.db.models import Base

from app.rag.retriever import retrieve_context
from app.rag.generator import generate_response

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Medical RAG System")

patients = []

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    diagnosis: str
    medical_history: str

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
async def root():
    return {"message": "Medical RAG System Running"}

@app.post("/patients")
async def create_patient(patient: PatientCreate):

    patients.append(patient.dict())

    medical_text = f"""
    Name: {patient.name}
    Age: {patient.age}
    Gender: {patient.gender}
    Diagnosis: {patient.diagnosis}
    Medical History: {patient.medical_history}
    """

    add_document(medical_text)

    return {
        "message": "Patient added successfully",
        "data": patient
    }

@app.get("/patients")
async def get_patients():
    return patients

@app.post("/ask")
async def ask_question(request: QuestionRequest):

    retrieved_docs = retrieve_context(request.question)

    answer = generate_response(
        retrieved_docs,
        request.question
    )

    return {
        "question": request.question,
        "retrieved_context": retrieved_docs,
        "answer": answer
    }
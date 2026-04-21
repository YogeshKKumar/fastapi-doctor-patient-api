from fastapi import APIRouter
from uuid import uuid4
from typing import List
from app.schemas.patient import PatientCreate, PatientResponse
from app.database.db import patients_db

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/", response_model=PatientResponse, status_code=201)
def create_patient(patient: PatientCreate):
    new_patient = patient.dict()
    new_patient["id"] = str(uuid4())

    patients_db.append(new_patient)
    return new_patient


@router.get("/", response_model=List[PatientResponse])
def get_patients():
    return patients_db
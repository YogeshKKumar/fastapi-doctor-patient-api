from fastapi import APIRouter, HTTPException
from uuid import uuid4
from typing import List
from app.schemas.doctor import DoctorCreate, DoctorResponse
from app.database.db import doctors_db

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.post("/", response_model=DoctorResponse, status_code=201)
def create_doctor(doctor: DoctorCreate):
    new_doctor = doctor.dict()
    new_doctor["id"] = str(uuid4())

    doctors_db.append(new_doctor)
    return new_doctor


@router.get("/", response_model=List[DoctorResponse])
def get_doctors():
    return doctors_db


@router.get("/{doctor_id}", response_model=DoctorResponse)
def get_doctor(doctor_id: str):
    for doc in doctors_db:
        if doc["id"] == doctor_id:
            return doc
    raise HTTPException(status_code=404, detail="Doctor not found")
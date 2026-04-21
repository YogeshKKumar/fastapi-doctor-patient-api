from fastapi import FastAPI
from app.routes import doctor, patient

app = FastAPI()

app.include_router(doctor.router)
app.include_router(patient.router)
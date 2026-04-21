from pydantic import BaseModel, Field

class PatientCreate(BaseModel):
    name: str
    age: int = Field(..., gt=0)
    phone: str


class PatientResponse(PatientCreate):
    id: str
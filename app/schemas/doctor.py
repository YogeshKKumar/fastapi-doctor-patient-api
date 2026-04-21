from pydantic import BaseModel, EmailStr

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True


class DoctorResponse(DoctorCreate):
    id: str
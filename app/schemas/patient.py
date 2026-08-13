from pydantic import BaseModel, EmailStr


class PatientBase(BaseModel):
    name: str
    email: EmailStr
    phone: str


class PatientCreate(PatientBase):
    pass


class PatientResponse(PatientBase):
    id: str

    model_config = {
        "from_attributes": True,
    }
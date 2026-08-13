from pydantic import BaseModel


class DoctorBase(BaseModel):
    name: str
    specialization: str


class DoctorCreate(DoctorBase):
    pass


class DoctorResponse(DoctorBase):
    id: str

    model_config = {
        "from_attributes": True,
    }